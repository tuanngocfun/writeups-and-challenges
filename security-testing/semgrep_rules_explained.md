# Semgrep Rules — Full Guide + Safe Lab Steps

**Scope & intent.** This document is for _defensive security training_ on **your own lab code** only. Do not run these techniques against systems you don’t own or explicitly control. All PoCs here are **sandbox‑safe** and use benign payloads (e.g., creating files in `/tmp/`), so you can validate issues without harming a machine.

---

## Quick start (your repo layout)

- Rules: `rules/`
- Samples: `semgrep_sample.py` (vuln), `semgrep_sample_fixed.py` (fixed), `vuln.c` (vuln), `fix_vuln.c` (fixed)
- Reports: `semgrep-report.json`, `semgrep-report.sarif`

**Run Semgrep**

```bash
# Scan a file with your custom rules
semgrep --config rules/ semgrep_sample.py

# Full JSON + SARIF reports
semgrep --config rules/ --json > semgrep-report.json
semgrep --config rules/ --sarif > semgrep-report.sarif
```

---

## 1) C buffer overflows — `c_bof.yml`

### Rules
- `c-unsafe-gets`: flags `gets($X)`
- `c-unsafe-strcpy`: flags `strcpy($DST, $SRC)`
- `c-unsafe-sprintf`: flags `sprintf($BUF, $FMT, ...)`

### Why vulnerable
These APIs do not bound writes. User input longer than the destination buffer **overwrites adjacent memory** (stack or heap), causing crashes or control‑flow hijack under the right conditions.

### Minimal vulnerable example
```c
// vuln.c (already in your repo)
#include <stdio.h>
#include <string.h>

void copy(char *src) {
    char buf[32];
    strcpy(buf, src);      // ❌ no length bound
    printf("Copied: %s\n", buf);
}

int main() {
    char input[256];
    printf("Enter: ");
    gets(input);           // ❌ deprecated & dangerous
    copy(input);
    return 0;
}
```

### Safe lab PoC
```bash
# Compile with and without sanitizers to observe behavior
gcc -O0 -g vuln.c -o vuln
./vuln <<<'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA'

# With AddressSanitizer (strongly recommended)
gcc -O0 -g -fsanitize=address -fno-omit-frame-pointer vuln.c -o vuln_asan
./vuln_asan <<<'A'*80
```
**Expected:** ASan reports stack-buffer-overflow (or program crashes without ASan).

### Fix (your fixed sample)
```c
// fix_vuln.c
#include <stdio.h>
#include <string.h>

void copy(const char *src) {
    char buf[32];
    snprintf(buf, sizeof(buf), "%s", src);  // ✅ bounded
    printf("Copied: %s\n", buf);
}

int main() {
    char input[256];
    printf("Enter: ");
    if (!fgets(input, sizeof(input), stdin)) return 1;   // ✅ safe input
    input[strcspn(input, "\n")] = '\0';
    copy(input);
    return 0;
}
```
**Rebuild & test:**
```bash
gcc -O0 -g -fsanitize=address -fno-omit-frame-pointer fix_vuln.c -o fix_asan && ./fix_asan
```

**Hardening tips**
- Prefer `fgets`, `snprintf`, and perform explicit bounds checks.
- Compile with `-D_FORTIFY_SOURCE=2 -fstack-protector-strong -fPIE -pie` where possible.

---

## 2) Python command injection — `py_cmdinj_taint.yml`

### Rule intent
Flags **user-controlled** data reaching shell execution: `os.system`, `subprocess.*(shell=True)`, or raw `subprocess` with untrusted strings.

### Why vulnerable
Shell interprets metacharacters (`; & | $( ) \` ...`). If input is not strictly controlled, attackers can run **additional commands**.

### Minimal vulnerable example
```python
# semgrep_sample.py (snippet)
user_input = input("Insert a command: ")
os.system(user_input)  # ❌ dangerous
```

### Safe lab PoC (benign)
```bash
python3 - <<'PY'
import os
cmd = "echo SAFE && whoami"
# Simulate the vulnerable path:
os.system(cmd)  # would also run 'whoami' due to '&&'
PY
```

### Fix patterns
- **No shell**: use argv lists.
- **Allow‑list**: map known tokens to argv.

```python
import subprocess
cmd = input("Insert a command [date|whoami]: ").strip()
ALLOWED = {"date": ["date"], "whoami": ["whoami"]}
if cmd in ALLOWED:
    subprocess.run(ALLOWED[cmd], check=True)  # ✅ no shell
else:
    print("Command not allowed")
```

**Verification:** Semgrep should stop flagging after this change (as in your `semgrep_sample_fixed.py`).

---

## 3) Python path traversal (write) — `py_path_traversal.yml`

### Rule intent
Flags user-controlled **paths** flowing into file **write** sinks (`open(..., "w"/"wb")`, etc.).

### Why vulnerable
`../../..` can escape intended directories and **overwrite** arbitrary files (webroots, configs, cron).

### Minimal vulnerable example
```python
# demo_path_traversal.py
from pathlib import Path

filename = input("Filename to write: ")  # user-controlled
with open(filename, "w") as f:           # ❌ direct write
    f.write("demo")
print("Wrote:", filename)
```

### Safe lab PoC
```bash
python3 demo_path_traversal.py <<<'../../tmp/ok.txt'   # Try escaping upward
# On some shells you may need quotes to preserve ../
```

### Fix
```python
import os, pathlib

BASE = pathlib.Path("./uploads").resolve()
BASE.mkdir(parents=True, exist_ok=True)

name = input("Filename: ")
target = (BASE / name).resolve()
if not str(target).startswith(str(BASE) + os.sep) and target != BASE:
    raise ValueError("Invalid path")

with open(target, "w") as f:
    f.write("demo")
print("Wrote:", target)
```

---

## 4) Python insecure pickle — `py_pickle.yml`

### Rule intent
Flags `pickle.loads($DATA)` on untrusted data.

### Why vulnerable
Pickle can **execute code** during deserialization (via `__reduce__`).

### Safe lab PoC (benign effect only)
```python
# demo_pickle_poc.py
import pickle, os

class Exploit:
    def __reduce__(self):
        # Benign: create a marker file in /tmp (safe demonstration)
        return (os.system, ("echo PICKLE_POC > /tmp/pickle_poc",))

payload = pickle.dumps(Exploit())
print("Payload length:", len(payload))
pickle.loads(payload)  # This will create /tmp/pickle_poc on your own machine
print("Done")
```

> Only run in a sandbox or your own machine. Avoid any destructive commands.

### Fix
- Do **not** unpickle untrusted data. Use `json`/`msgpack`/protocol buffers.
- If absolutely necessary, implement strict allow‑lists with custom reducers (still risky).

---

## 5) Python hardcoded secrets — `py_secrets.yml`

### Rule intent
Flags assignments that **look like secrets** (e.g., `password`, `api_key`, `token`) bound to string literals.

### Why vulnerable
Secrets in source code **leak** through repos, logs, or error messages. Hard to rotate and audit.

### Fix
- Read from environment or a secret manager:
```python
import os
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
```

### Practice
- Add a pre‑commit hook that blocks commits containing common secret patterns.
- Rotate any leaked credentials immediately.

---

## 6) Python SQL injection — `py_sql_injection.yml`

### Rule intent
- `py-sqli-taint`: flags user input flowing to `cursor.execute($Q)` with **single argument** (non‑parameterized).
- `py-sqli-fstring-var-execute`: flags f-strings assigned to a var then passed to `execute`.

### Why vulnerable
String‑built queries allow attackers to inject clauses like `OR '1'='1'`, tamper with logic, or perform destructive writes.

### Safe lab PoC (SQLite, benign)
```python
# demo_sqli.py
import sqlite3, os
db = "demo.db"
if os.path.exists(db): os.remove(db)

con = sqlite3.connect(db)
cur = con.cursor()
cur.execute("CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT)")
cur.executemany("INSERT INTO users(username) VALUES(?)", [("alice",),("bob",)])
con.commit()

username = input("Username: ")
# ❌ vulnerable query
q = f"SELECT * FROM users WHERE username = '{username}'"
for row in cur.execute(q):
    print(row)
```

**Try inputs:**
- `alice` (normal)
- `x' OR '1'='1` (returns all rows)

### Fix (parameterized)
```python
# demo_sqli_fixed.py
import sqlite3
con = sqlite3.connect("demo.db")
cur = con.cursor()
username = input("Username: ")
for row in cur.execute("SELECT * FROM users WHERE username = ?", (username,)):
    print(row)
```
Semgrep should no longer flag parameterized calls.

---

## 7) Python weak randomness — `py_weak_random.yml`

### Rule intent
Flags `random.*` used in **security contexts** (OTP, tokens, password resets).

### Why vulnerable
`random` is **predictable** under certain conditions. Not suitable for secrets.

### Fix
```python
import secrets, string
token = secrets.token_urlsafe(16)
otp = secrets.randbelow(10**6)  # 0..999999
alphabet = string.ascii_letters + string.digits
temp_pw = "".join(secrets.choice(alphabet) for _ in range(20))
```

### Exercise
Write a unit test asserting tokens are not trivially guessable (length, charset, uniqueness).

---

## 8) Python unsafe YAML load — `py_yaml_unsafe.yml`

### Rule intent
Flags `yaml.load(DATA, ...)` (unsafe) vs `yaml.safe_load(DATA)`.

### Why vulnerable
`yaml.load` can construct arbitrary Python objects which may execute code via constructors.

### Safe lab PoC (benign effect only)
```python
# demo_yaml_poc.py
import yaml
payload = "!!python/object/apply:os.system ['echo YAML_POC > /tmp/yaml_poc']"
# Do NOT run yaml.load on untrusted input in real apps
obj = yaml.load(payload, Loader=yaml.FullLoader)  # ⚠️ will execute benign command
print("Done")
```
> Use only in a sandbox you control.

### Fix
```python
import yaml
obj = yaml.safe_load(user_supplied_yaml)  # ✅ safe for untrusted data
```

---

## Semgrep rule engineering tips (from your edits)

- YAML with `%` in patterns: prefer quoting or `pattern-regex` to avoid parse errors.
- For SQLi, restricting sinks to `execute($Q)` (single argument) is a good heuristic to avoid false positives when parameters are used.
- Use **taint mode** with clear sources/sinks/propagators; keep propagators minimal to reduce noise.
- Pair Semgrep with **runtime checks** (e.g., DB logs for unparameterized queries, shell command audit) to validate findings.

---

## Blue‑team verification & hardening checklist

- **Command execution:** search for `os.system`, `Popen`, `run`, and check any use of `shell=True`.
- **Deserialization:** ban `pickle.loads` and `yaml.load` on networked inputs.
- **SQL:** enforce parameterized queries in linters/CI; reject PRs that interpolate into SQL.
- **Secrets:** environment/secret manager; rotate on leak; add commit hooks.
- **C/C++:** ban dangerous APIs; compile with sanitizers in CI for test builds.
- **Path handling:** normalize + ensure paths remain under approved roots.
- **Semgrep in CI:** treat `ERROR` findings as blockers; require justification + follow‑up for `WARNING`.

---

## How to study with this guide

1. Run each PoC in a **throwaway** VM/container.
2. Observe Semgrep findings **before** and **after** fixes.
3. Capture screenshots of sanitizer/semgrep outputs for your notes.
4. Reflect: What assumptions did the rule make? Any false positives/negatives? How would an attacker pivot from here? What defense‑in‑depth would stop them earlier?

---

*Last updated:* 2025‑09‑22
