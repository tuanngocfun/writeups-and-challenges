# MD5 Collision on ELF — Full Step‑by‑Step Tutorial + Theory & Exam Prep

> **Goal:** Reproduce (and understand) a working demo where two different Linux ELF binaries have **identical MD5 hashes** yet **different runtime behavior**.
>
> **Deliverables you can download right now (built from this exact pipeline):**
>
> * `good.exe` → prints `SUM=15710` then **BENIGN** — [download](sandbox:/mnt/data/good.exe)
> * `evil.exe` → prints `SUM=16221` then **MALICIOUS** — [download](sandbox:/mnt/data/evil.exe)
> * Same MD5 for both: **401bd11cd40400d12db560d8ea14d840**
> * Full run log: [final\_run\_report.json](sandbox:/mnt/data/final_run_report.json)
> * Collision blocks: [P.bin](sandbox:/mnt/data/P.bin), [Q.bin](sandbox:/mnt/data/Q.bin)
> * Assembly pieces: [prefix](sandbox:/mnt/data/prefix), [suffix](sandbox:/mnt/data/suffix), [pfull](sandbox:/mnt/data/pfull), [qfull](sandbox:/mnt/data/qfull)
> * Source & original binary: [show\_sum.c](sandbox:/mnt/data/show_sum.c), [orig\_show\_sum.exe](sandbox:/mnt/data/orig_show_sum.exe)

---

## Table of Contents

1. [High‑Level Overview](#high-level-overview)
2. [Theory Primer (Hash Functions, MD5, and Why This Works)](#theory-primer)
3. [ELF Basics You Need](#elf-basics)
4. [Practical: Build the Minimal Demo Program](#practical-build)
5. [Find the Exact File Offset to Patch](#find-offset)
6. [Generate the MD5 Collision After a Fixed Prefix](#generate-collision)
7. [Assemble Two Binaries and Verify](#assemble-verify)
8. [One‑Command Reproduction Script](#one-command)
9. [Troubleshooting & Common Pitfalls](#troubleshooting)
10. [Security Implications & Defenses](#defenses)
11. [Exam Prep: Concepts, Q\&A, and Quick Checks](#exam-prep)
12. [Appendix: Helper Scripts & Notes](#appendix)

---

## 1) High‑Level Overview <a id="high-level-overview"></a>

We craft a tiny C program that:

* Declares a global `hero[512]` array in **`.data`**.
* At runtime, computes the sum of the **first 128 bytes** of `hero`, prints `SUM=...`, then prints **BENIGN** or **MALICIOUS** depending on parity (even/odd).

We then:

1. Compile the ELF with **no PIE** and **no PIC** so `.data` placement is stable.
2. Locate the **file offset** where `hero` lives.
3. Choose a **64‑byte–aligned 128‑byte window** *inside* `hero[0..127]`.
4. Split the file: `prefix` = ELF bytes before the window; `suffix` = bytes after the window.
5. Use `md5collgen` to generate a **pair of 128‑byte blocks** `P` and `Q` such that:

   * `MD5(prefix || P || suffix) == MD5(prefix || Q || suffix)`
6. Because `P` and `Q` differ at several positions, the runtime **sum** changes → parity changes → **behavior differs**.

**This is a textbook demonstration** of why MD5 **must not** be relied on for software integrity or security.

**Ground truth from my run (included above):**

* `.data` contains `hero`. `hero` file offset: **12352**.
* Collision window start: **12352** (size 128 bytes, aligned to 64).
* Differing byte indices within the 128B window (P vs Q): `[19, 45, 59, 83, 109, 110, 123]`.
* Outputs:

  * `good.exe` → `SUM=15710`, **BENIGN**
  * `evil.exe` → `SUM=16221`, **MALICIOUS**
* `MD5(good.exe) = MD5(evil.exe) = 401bd11cd40400d12db560d8ea14d840`

---

## 2) Theory Primer <a id="theory-primer"></a>

### 2.1 Cryptographic Hash Properties (definitions you must know)

For an *n*-bit hash (e.g., MD5 has *n* = 128):

* **Preimage Resistance:** Given a hash value *y*, hard to find *x* s.t. `H(x) = y`.
* **Second‑Preimage Resistance:** Given a specific *x*, hard to find *x’ ≠ x* s.t. `H(x’) = H(x)`.
* **Collision Resistance:** Hard to find *any* pair *(x, x’), x ≠ x’* with `H(x) = H(x’)`.

  * Generic birthday attack costs ≈ `2^(n/2)` (≈ `2^64` for MD5) — but **MD5 is broken** far below that by cryptanalysis.

### 2.2 Merkle–Damgård & “Append‑Same‑Suffix”

Most classic hashes (MD5, SHA‑1, SHA‑2) process messages by blocks using an iterated compression function. This **implies**:

* If `H(M) = H(N)`, then for any common suffix `T`, `H(M || T) = H(N || T)`.
* Attackers exploit this to turn a collision on a **prefix** into a collision on the **final binary** after appending the same suffix (relocations, rest of `.data`, `.text`, etc.).

### 2.3 MD5 Status (why this is not theoretical)

* MD5 has had practical collision attacks for many years (Wang et al., 2004+; Stevens et al., 2007+), including **chosen‑prefix collisions**.
* Tooling such as **HashClash** (Marc Stevens et al.) and education labs (e.g., **SEED Labs**) provide practical generators. Our demo uses `md5collgen` to build a **fixed‑prefix collision** (the entire ELF *before* the 128B window acts as the prefix).

### 2.4 Fixed‑Prefix vs Chosen‑Prefix Collisions

* **Fixed‑prefix**: the prefix (bytes before the collision window) is identical for both messages; we only pick the different 128B P/Q.
* **Chosen‑prefix**: attacker can choose two different prefixes *Pfx1*, *Pfx2* and still force a collision by appending tailored paddings/blocks. Harder, but feasible against MD5.

**Exam tip:** Be able to explain why *fixed‑prefix* plus **append‑same‑suffix** yields identical hashes, and why *chosen‑prefix* is even stronger.

---

## 3) ELF Basics You Need <a id="elf-basics"></a>

* **Sections**: `.text` (code), `.data` (initialized globals), `.bss` (zero‑initialized globals), etc.
* **Symbols**: addresses (VMAs) map into sections. Use `nm` to get symbol VMAs.
* **File offsets**: use `readelf -S -W` to map a section’s VMA **address range** to its **file offset range**. Then `file_off(symbol) = sec_off + (sym_addr - sec_addr)`.
* **Why `-no-pie -fno-pic -O0`?**

  * **No PIE/PIC** helps make `.data` placement deterministic in the file.
  * **-O0** avoids compiler optimizations that might fold constants or alter layout.

---

## 4) Practical: Build the Minimal Demo Program <a id="practical-build"></a>

Create `show_sum.c`:

```c
#include <stdio.h>
#include <string.h>
#include <stdint.h>

#ifndef HERO_SIZE
#define HERO_SIZE 512
#endif

// Ensure this lands in .data, not .bss
unsigned char hero[HERO_SIZE] = { [0 ... HERO_SIZE-1] = 0x41 }; // 'A'

int main(void) {
    int sum = 0;
    for (int i = 0; i < 128; ++i) sum += hero[i];
    printf("SUM=%d\n", sum);
    if ((sum % 2) == 0) puts("BENIGN");
    else                puts("MALICIOUS");
    return 0;
}
```

Compile:

```bash
gcc -O0 -no-pie -fno-pic -o show_sum show_sum.c
```

At this point, `./show_sum` will print a fixed sum (all 0x41) and BENIGN.

---

## 5) Find the Exact File Offset to Patch <a id="find-offset"></a>

1. Get the symbol address (VMA) of `hero`:

   ```bash
   nm -n show_sum | awk '$3=="hero" {print $1, $2, $3}'
   # Example from my run: 0000000000404040 D hero
   ```
2. Map section addresses to file offsets:

   ```bash
   readelf -S -W show_sum | sed -n 's/^\s*\[[^]]*\]\s\+\(\S\+\)\s\+\S\+\s\+\([0-9A-Fa-f]\+\)\s\+\([0-9A-Fa-f]\+\)\s\+\([0-9A-Fa-f]\+\).*/\1 \2 \3 \4/p'
   # name  sec_addr  sec_off  sec_size
   # Example: .data  0000000000404020 0000000000003020 0000000000000220
   ```
3. Compute **file offset** of `hero`:

   ```text
   hero_file_off = sec_off + (hero_addr - sec_addr)
   # In my build: hero_file_off = 12352
   ```
4. Choose a **128B** collision window, **64‑byte aligned**, **fully inside** `hero[0..511]`.

   * My run: window start = **12352**, size = **128**.

Then split the ELF:

```bash
# bytes before the window
dd if=show_sum of=prefix bs=1 count=$((12352)) status=none
# the 128B window (optional: save original for curiosity)
dd if=show_sum of=orig_mid.bin bs=1 skip=$((12352)) count=128 status=none
# the remaining suffix
file_size=$(stat -c%s show_sum)
offset_after=$((12352+128))
length_after=$((file_size - offset_after))
dd if=show_sum of=suffix bs=1 skip=$((offset_after)) count=$((length_after)) status=none
```

---

## 6) Generate the MD5 Collision After a Fixed Prefix <a id="generate-collision"></a>

You need the collision generator (the education/lab binary is often named `md5collgen`). Make it executable and run:

```bash
chmod +x ./md5collgen
./md5collgen -p prefix -o pfull qfull
```

* This produces `pfull = prefix || P` and `qfull = prefix || Q` where `P` and `Q` are 128‑byte collision blocks.
* (Some builds also support `-q -o P.bin Q.bin` to emit blocks directly; here we use `pfull/qfull`.)

**Why this works:** Merkle–Damgård + MD5’s broken compression allow finding two different 128B blocks `P` and `Q` that **continue from the same internal state** (after hashing `prefix`) to end with the **same MD5**.

---

## 7) Assemble Two Binaries and Verify <a id="assemble-verify"></a>

Append the **same** `suffix` to both `pfull` and `qfull`:

```bash
cat pfull suffix > good.exe
cat qfull suffix > evil.exe

md5sum good.exe evil.exe
# → hashes should be identical

chmod +x good.exe evil.exe
./good.exe
./evil.exe
```

Because the 128B window overlays the first 128 bytes of `hero`, `P` and `Q` change the `SUM` value. In my successful run:

* `good.exe` → `SUM=15710` → **BENIGN**
* `evil.exe` → `SUM=16221` → **MALICIOUS**
* `MD5(good.exe) = MD5(evil.exe) = 401bd11cd40400d12db560d8ea14d840`

**Inspect where `P` and `Q` differ:**

```bash
cmp -l P.bin Q.bin | awk '{print $1-1}' | head   # zero‑based indices
# My run (within the 128B window): 19, 45, 59, 83, 109, 110, 123
```

> If both prints show the same parity (both BENIGN): just rerun the generator once or in a short loop until parities differ (see Appendix for an automated loop).

---

## 8) One‑Command Reproduction Script <a id="one-command"></a>

Save as `make_md5_collision_demo.sh` and run with `chmod +x make_md5_collision_demo.sh md5collgen && ./make_md5_collision_demo.sh`.

```bash
#!/usr/bin/env bash
set -euo pipefail

# 1) Build source
cat > show_sum.c <<'C'
#include <stdio.h>
#include <stdint.h>
#ifndef HERO_SIZE
#define HERO_SIZE 512
#endif
unsigned char hero[HERO_SIZE] = { [0 ... HERO_SIZE-1] = 0x41 };
int main(void){
    int sum=0; for(int i=0;i<128;++i) sum+=hero[i];
    printf("SUM=%d\n", sum);
    puts((sum%2)==0?"BENIGN":"MALICIOUS");
    return 0;
}
C

gcc -O0 -no-pie -fno-pic -o show_sum show_sum.c

# 2) Locate hero file offset via nm + readelf
hero_addr_hex=$(nm -n show_sum | awk '$3=="hero"{print $1}')
hero_addr=$((16#$hero_addr_hex))
readelf -S -W show_sum | awk 'NR>4{print}' > sections.txt
# name addr off size
awk 'match($0,/\[[^]]+\]\s+(\S+)\s+\S+\s+([0-9A-Fa-f]+)\s+([0-9A-Fa-f]+)\s+([0-9A-Fa-f]+)/,m){
  printf "%s %s %s %s\n", m[1], m[2], m[3], m[4]
}' sections.txt > secmap.txt

hero_off=-1
while read -r name addr off size; do
  sa=$((16#$addr)); so=$((16#$off)); ss=$((16#$size))
  if (( hero_addr >= sa && hero_addr < sa+ss )); then
    hero_off=$((so + (hero_addr - sa)))
    sec_name=$name; sec_sa=$sa; sec_so=$so; sec_ss=$ss
    break
  fi
done < secmap.txt

if (( hero_off < 0 )); then echo "Failed to map hero"; exit 1; fi

# 3) Choose 64‑byte‑aligned 128‑byte window within hero[0..511]
BLOCK=128; ALIGN=64
start=$(( ( (hero_off + ALIGN - 1) / ALIGN ) * ALIGN ))
# Ensure fits inside hero region
hero_end=$((hero_off + 512))
if (( start + BLOCK > hero_end )); then start=$(( (hero_end - BLOCK) / ALIGN * ALIGN )); fi

# 4) Split prefix / suffix
size=$(stat -c%s show_sum)
end=$((start + BLOCK))
pre_bytes=$start
suf_bytes=$((size - end))

dd if=show_sum of=prefix bs=1 count=$pre_bytes status=none
# dd if=show_sum of=orig_mid.bin bs=1 skip=$start count=$BLOCK status=none

dd if=show_sum of=suffix bs=1 skip=$end count=$suf_bytes status=none

# 5) Generate a fixed‑prefix collision; try up to 10 attempts to get parity difference
attempts=10
for i in $(seq 1 $attempts); do
  ./md5collgen -p prefix -o pfull qfull >/dev/null
  cat pfull suffix > good.exe
  cat qfull suffix > evil.exe
  chmod +x good.exe evil.exe
  out1=$(./good.exe); out2=$(./evil.exe)
  sum1=$(echo "$out1" | awk -F= '/^SUM=/{print $2}')
  sum2=$(echo "$out2" | awk -F= '/^SUM=/{print $2}')
  if [[ -n "$sum1" && -n "$sum2" ]]; then
    if (( (sum1%2) != (sum2%2) )); then
      echo "Success on attempt $i"; break
    fi
  fi
done

md5sum good.exe evil.exe
./good.exe; ./evil.exe
```

> This script auto‑retries the generator until the two sums have **different parity** (so the prints differ) while keeping MD5 identical.

---

## 9) Troubleshooting & Common Pitfalls <a id="troubleshooting"></a>

* **`./md5collgen: Permission denied`** → `chmod +x md5collgen`.
* **`md5collgen: not found`** → run `./md5collgen` from the directory it’s in; ensure no missing dynamic libs.
* **SEGFAULT** at runtime → you likely placed the 128B window somewhere unsafe (e.g., overlapping headers or GOT). Keep it **inside `.data`** within `hero`.
* **MD5s are different** → ensure you appended the **same** `suffix` to both; do **not** recompile between building `pfull`/`qfull` and assembling the final files.
* **Both print BENIGN** → That’s OK cryptographically; just rerun the collision generation until sums have different parity (script above automates this).
* **PIE enabled** → If you compiled without `-no-pie`, layout will vary; always use the stated flags.

---

## 10) Security Implications & Defenses <a id="defenses"></a>

* **Do not use MD5** (or SHA‑1) for any security‑relevant integrity checks.
* Prefer **SHA‑256 / SHA‑3** and combine with **digital signatures** (e.g., Ed25519, ECDSA, RSA‑PSS) to authenticate binaries.
* When verifying artifacts: use **signatures** rather than bare hashes. Example with OpenSSL:

  ```bash
  # Sign
  openssl dgst -sha256 -sign priv.pem -out app.sig app.bin
  # Verify
  openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin
  ```
* Supply‑chain: use frameworks with **content trust** / **TUF** / **Sigstore**; store policies that reject weak algorithms.

---

## 11) Exam Prep <a id="exam-prep"></a>

### 11.1 Definitions (must be precise)

* **Collision resistance**: Hard to find *any* two distinct inputs with the same hash. Generic cost ≈ `2^(n/2)` (birthday bound).
* **Second‑preimage resistance**: Given a specific input *x*, hard to find *x’ ≠ x* with the same hash.
* **Preimage resistance**: Given *y*, hard to find *x* with `H(x)=y`.

**Hierarchy intuition:** Collision resistance ⇒/≠ preimage resistance (not strictly implied in either direction for arbitrary constructions). Be able to provide counterexamples in theory questions.

### 11.2 Why our attack works on MD5 but not (practically) on SHA‑256

* MD5’s compression function is broken by differential cryptanalysis, enabling very cheap collisions (seconds/minutes), including fixed‑prefix and chosen‑prefix variants. SHA‑256 remains collision‑resistant at practical scales.

### 11.3 Merkle–Damgård Implications

* **Append‑same‑suffix**: If two prefixes collide, appending the same tail preserves the collision.
* **Length extension**: For MD5/SHA‑1/SHA‑256 (not SHA‑3), given `H(M)` and `|M|`, attacker can compute `H(M || pad(M) || X)` without knowing *M*. HMAC fixes this.

### 11.4 Typical Exam Questions

1. **Prove/Explain** the append‑same‑suffix property for Merkle–Damgård hashes.
2. **Contrast** collision vs second‑preimage difficulty; give complexity numbers.
3. **Explain** why digital signatures prevent the MD5 "same hash, different behavior" problem.
4. **Describe** chosen‑prefix collision and a real‑world risk (e.g., forging two signed documents with different content but same hash).
5. **ELF mapping**: Given symbol VMA and section table, compute file offset.

### 11.5 Quick Self‑Checks

* If `H(M)=H(N)`, is `H(M||T)=H(N||T)` for any `T`? → **Yes** (Merkle–Damgård).
* Can HMAC‑MD5 still be secure? → **Yes**, HMAC’s design resists MD to a large degree; but prefer HMAC‑SHA‑256 today.
* Why `-no-pie` here? → Stable file layout to target a specific data window.

---

## 12) Appendix <a id="appendix"></a>

### 12.1 Auto‑retry (Python) to ensure different parity

This helper repeats collision generation until the two programs print different BENIGN/MALICIOUS while keeping MD5 equal.

```python
#!/usr/bin/env python3
import os, subprocess, hashlib, json, shutil

md5collgen = './md5collgen'

def md5sum(p):
    h=hashlib.md5();
    with open(p,'rb') as f:
        for ch in iter(lambda: f.read(1<<20), b''):
            h.update(ch)
    return h.hexdigest()

for i in range(1, 11):
    subprocess.check_call([md5collgen, '-p', 'prefix', '-o', 'pfull', 'qfull'])
    open('good.exe','wb').write(open('pfull','rb').read() + open('suffix','rb').read())
    open('evil.exe','wb').write(open('qfull','rb').read() + open('suffix','rb').read())
    os.chmod('good.exe',0o755); os.chmod('evil.exe',0o755)
    g = subprocess.run(['./good.exe'], text=True, capture_output=True)
    e = subprocess.run(['./evil.exe'], text=True, capture_output=True)
    s1 = int([l for l in g.stdout.splitlines() if l.startswith('SUM=')][0].split('=')[1])
    s2 = int([l for l in e.stdout.splitlines() if l.startswith('SUM=')][0].split('=')[1])
    if s1%2 != s2%2 and md5sum('good.exe')==md5sum('evil.exe'):
        print('Success on attempt', i)
        break
```

### 12.2 Inspecting the differing byte positions

```bash
cmp -l P.bin Q.bin | awk '{print $1-1}' | paste -sd, -
```

### 12.3 What each artifact means

* `prefix` — all bytes before the 128B collision window.
* `P.bin` / `Q.bin` — the two 128B collision blocks.
* `pfull` / `qfull` — `prefix || P` and `prefix || Q`.
* `suffix` — bytes after the collision window.
* `good.exe` / `evil.exe` — final binaries: **identical MD5**, **different behavior**.
* `final_run_report.json` — machine‑readable record of offsets, MD5, outputs; easy to attach in submissions.

### 12.4 References (further reading)

* HashClash tools & papers (Marc Stevens et al.) — collision & chosen‑prefix attacks.
* SEED Labs: *MD5 Collision Attack Lab* — step‑by‑step educational exercise.
* Wikipedia: Merkle–Damgård construction; MD5.

*Note:* This tutorial intentionally avoids exotic ELF patching. Everything happens **inside `.data`**, minimizing risk of runtime crashes while remaining faithful to the cryptographic point.

---

## ✅ Your Ready‑Made Deliverables (from my run)

* `good.exe` — [download](sandbox:/mnt/data/good.exe)
* `evil.exe` — [download](sandbox:/mnt/data/evil.exe)
* `final_run_report.json` — [download](sandbox:/mnt/data/final_run_report.json)
* `P.bin` — [download](sandbox:/mnt/data/P.bin)
* `Q.bin` — [download](sandbox:/mnt/data/Q.bin)
* `pfull` — [download](sandbox:/mnt/data/pfull)
* `qfull` — [download](sandbox:/mnt/data/qfull)
* `prefix` — [download](sandbox:/mnt/data/prefix)
* `suffix` — [download](sandbox:/mnt/data/suffix)
* `show_sum.c` — [download](sandbox:/mnt/data/show_sum.c)
* `orig_show_sum.exe` — [download](sandbox:/mnt/data/orig_show_sum.exe)

