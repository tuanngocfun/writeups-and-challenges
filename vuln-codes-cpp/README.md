# C++ Sanitizers Lab – AddressSanitizer (ASan) & UndefinedBehaviorSanitizer (UBSan)

Hands‑on notes for each demo program you ran, including: minimal code, how to build, what the sanitizer reports mean, and a safe patch or instrumentation tip.

> Toolchain used below: **Clang** (C++17), with `-O0 -g -fno-omit-frame-pointer`. Replace `clang++` with your compiler as needed.

---

## Quick flags cheat‑sheet

* **ASan (memory safety)**: `-fsanitize=address -fno-omit-frame-pointer`
  Useful env: `ASAN_OPTIONS=detect_stack_use_after_return=1` (for UAR)
* **UBSan (undefined behavior)**: `-fsanitize=undefined` or focused flags like `-fsanitize=shift`
* **Stricter halting**: add `-fno-sanitize-recover=all` and `UBSAN_OPTIONS=print_stacktrace=1`

---

## Legend: ASan shadow bytes (what you saw in reports)

| Byte     | Meaning                                   |
| -------- | ----------------------------------------- |
| `00`     | Addressable                               |
| `01..07` | Partially addressable                     |
| `f1`     | Stack **left** redzone                    |
| `f2`     | Stack **mid** redzone                     |
| `f3`     | Stack **right** redzone                   |
| `f5`     | Stack **after return** (use‑after‑return) |
| `f8`     | Stack **use‑after‑scope**                 |
| `f9`     | Global redzone                            |
| `fa`     | Heap left redzone                         |
| `fd`     | Freed heap region                         |
| `fc`     | **Container overflow** (intra‑object)     |
| `ac`     | Array cookie                              |
| `bb`     | **Intra‑object** redzone                  |
| `ca`     | **Left alloca** redzone                   |
| `cb`     | **Right alloca** redzone                  |
| `fe`     | ASan internal                             |

These values match the legends shown in your runs and help decode “where” the bug occurs.

---

## 1) Array index OOB (stack) — `bounds.cpp`

```cpp
int main() {
    int a[4] = {0,1,2,3};
    int i = 5;
    return a[i]; // UB
}
```

**Build & run**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=undefined -fno-omit-frame-pointer \
  bounds.cpp -o bounds && ./bounds
# UBSan: runtime error: index 5 out of bounds for type 'int[4]'

clang++ -std=c++17 -O0 -g -fsanitize=address -fno-omit-frame-pointer \
  bounds.cpp -o bounds_asan && ./bounds_asan
# ASan: stack-buffer-overflow ... frame shows 'a' and the overflow offset
```

**Why**: Index `5` is past `[0..3]`. UBSan reports precise UB category; ASan shows memory overwrite/overread with shadow map and frame layout.

**Patch**: validate indices or use bounds‑checked containers (e.g., `std::array`, `.at()` in debug).

---

## 2) Container overflow within an object — `container_overflow.cpp`

```cpp
#include <iostream>
struct Box { int a[4]; int guard; };

int main() {
    Box b{}; b.guard = 777;
    for (int i=0;i<4;++i) b.a[i] = i;
    b.a[5] = 123;          // OOB in same object → corrupts guard
    std::cout << b.guard << "\n";
}
```

**Build & run (ASan)**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=address -fno-omit-frame-pointer \
  container_overflow.cpp -o container_overflow && ./container_overflow
# ASan: stack-buffer-overflow; legend often shows `fc` (container overflow)
```

**Why**: Writing past `a[3]` lands inside `guard`. ASan flags it as stack buffer overflow (sometimes annotated as container/intra‑object overflow depending on build).

**Instrument layout (optional)** — `container_overflow_patch.cpp`

```cpp
#include <iostream>
struct Box { int a[4]; int guard; };
int main() {
    Box b{};
    std::cout << "addr(&b)      = " << (void*)&b << "\n";
    std::cout << "addr(&b.a[0]) = " << (void*)&b.a[0] << "\n";
    for (int i=0;i<6;++i)
        std::cout << "addr(&b.a["<<i<<"]) = " << (void*)(&b.a[i]) << "\n";
    std::cout << "addr(&b.guard)= " << (void*)&b.guard << "\n";
}
```

This prints contiguous addresses so you can **see** that `a` lives next to `guard`.

**Patch**: never index beyond bounds; prefer `std::array<int,4>` + `.at(i)` in debug; assert index; fuzz tests.

---

## 3) Intra‑object overflow — `intra_object_overflow.cpp`

```cpp
#include <iostream>
struct S { char a[8]; int x; };
int main(){
    S s{}; s.x = 1234;
    for (int i=0;i<16;++i) s.a[i] = 'Z'; // overflows from a into x
    std::cout << s.x << "\n";
}
```

**Build & run**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=address -fno-omit-frame-pointer \
  intra_object_overflow.cpp -o intra_object_overflow && ./intra_object_overflow
# ASan: stack-buffer-overflow; legend may show `bb` (intra-object)
```

**Why**: The small `char[8]` buffer corrupts the adjacent `int x`.

**Patch**: respect buffer length; use `std::array<char,8>`; centralize serialize/pack logic to avoid magic bounds.

---

## 4) `alloca` OOB (dynamic stack buffer) — `alloca_oob.cpp`

```cpp
#include <alloca.h>
#include <cstring>
int main() {
    size_t n = 16;
    char* buf = (char*)alloca(n);
    std::memset(buf, 0, n);
    buf[-1] = 'L';      // left alloca redzone (ca)
    buf[n]  = 'R';      // right alloca redzone (cb)
}
```

**Build & run (ASan)**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=address -fno-omit-frame-pointer \
  alloca_oob.cpp -o alloca_oob && ./alloca_oob
# ASan: dynamic-stack-buffer-overflow, shadow shows `ca`/`cb`
```

**Safer layout trick** — `alloca_oob_patch.cpp`

```cpp
#include <alloca.h>
#include <cstring>
int main() {
    size_t n = 16;
    char* raw = (char*)alloca(n + 2); // pad both sides
    char* buf = raw + 1;              // center it
    std::memset(buf, 0, n);
    raw[0]     = 'L';  // now in-bounds
    raw[n + 1] = 'R';  // now in-bounds
}
```

This keeps your test writes in **addressable** memory (useful for demos). For production, avoid out‑of‑bounds entirely.

---

## 5) Double free — `double_free.cpp`

```cpp
#include <cstdlib>
int main() {
    int* p = (int*)std::malloc(16);
    std::free(p);
    std::free(p);   // double free
}
```

**ASan report**: "attempting double-free"; shows allocation and both frees.

**Patch**: set pointer to `nullptr` after free, or use RAII (`std::unique_ptr` with custom deleter for `malloc`).

---

## 6) Invalid free (non‑heap) — `invalid_free.cpp`

```cpp
#include <cstdlib>
int main() {
    int x = 42;
    std::free(&x); // not a heap allocation
}
```

**ASan report**: "attempting free on address which was not malloc()-ed", and points to the stack frame.

**Patch**: only free memory obtained via `malloc/new`. (Use owning smart pointers where possible.)

---

## 7) new/delete mismatch — `new_delete_mismatch.cpp`

```cpp
int main() {
    int* a = new int[4];
    for (int i=0;i<4;++i) a[i] = i;
    delete a;      // ❌ must be delete[]
}
```

**ASan report**: `alloc-dealloc-mismatch (operator new [] vs operator delete)` plus backtraces.

**Patch**: match forms exactly (`new`↔`delete`, `new[]`↔`delete[]`). Prefer containers (`std::vector`) to avoid manual lifetime.

---

## 8) Use‑after‑return (dangling) — `dangling_ref.cpp`

```cpp
__attribute__((noinline))
int* bad() {
    int x = 123;
    return &x; // returns pointer into dead frame
}
int main() {
    int* p = bad();
    (void)*p;
}
```

**Build & run**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=address -fno-omit-frame-pointer \
  -fsanitize-address-use-after-scope dangling_ref.cpp -o dangling_ref && ./dangling_ref
# ASan: stack-use-after-return (shadow often `f5`)
```

**Why**: Address of a local is returned; after function returns, stack is invalid.

**Patch**: return by value; or allocate on heap and transfer ownership safely.

> Tip: On some setups you additionally need the env `ASAN_OPTIONS=detect_stack_use_after_return=1`.

---

## 9) Unbounded recursion (stack overflow) — `stack_overflow.cpp`

```cpp
__attribute__((noinline)) void boom(int d) { boom(d+1); }
int main(){ boom(0); }
```

**ASan report**: `AddressSanitizer: stack-overflow` with a very deep recursive backtrace until the crash.

**Patch**: add a base case; or convert to iterative; or increase stack only if truly required (last resort).

---

## 10) Shift out of bounds — `shift.cpp`

```cpp
#include <cstdint>
int main() {
    uint32_t x = 1, y = 40;
    return (int)(x << y); // UB: shift >= width
}
```

**UBSan**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=undefined -fno-omit-frame-pointer \
  -fno-sanitize-recover=all shift.cpp -o shift
UBSAN_OPTIONS=print_stacktrace=1 ./shift
# runtime error: shift exponent 40 is too large for 32-bit type 'uint32_t'
```

**Patch**: mask exponent (`y &= 31` for 32‑bit) or branch‑check before shifting.

---

## 11) Misaligned pointer dereference — `misaligned.cpp`

```cpp
#include <cstdint>
#include <cstring>
int main() {
    alignas(1) char buf[16];
    int val = 0x12345678;
    std::memcpy(&buf[1], &val, sizeof(val));
    int* p = reinterpret_cast<int*>(&buf[1]); // misaligned on many archs
    return *p; // UB on architectures requiring alignment
}
```

**UBSan**

```bash
clang++ -std=c++17 -O0 -g -fsanitize=undefined misaligned.cpp -o misaligned && ./misaligned
# runtime error: load of misaligned address ... for type 'int', which requires 4 byte alignment
```

**Patch**: use `std::memcpy` into an `int tmp; std::memcpy(&tmp, &buf[1], 4);` then use `tmp`; or use `std::bit_cast` in C++20; or ensure proper `alignas(alignof(int))` and offset == multiple of 4.

---

## 12) Bonus: Why ASan vs UBSan outputs differ

* **UBSan** focuses on language UB categories (e.g., out‑of‑range index, invalid shift, misaligned access) with precise messages and usually continues execution unless `-fno-sanitize-recover=all`.
* **ASan** tracks poisoned memory with shadow bytes and halts on illegal memory accesses (overflows, UAF, double free, etc.). For the same bug (like OOB), ASan shows **where** the illegal memory is and which redzone got hit (stack/heap/global), while UBSan states **which rule** you violated.

---

## Minimal Makefile (optional)

```makefile
CXX      := clang++
CXXFLAGS := -std=c++17 -O0 -g -fno-omit-frame-pointer
ASAN     := -fsanitize=address
UBSAN    := -fsanitize=undefined

bounds_asan: bounds.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

bounds_ubsan: bounds.cpp
	$(CXX) $(CXXFLAGS) $(UBSAN) $< -o $@

container_overflow: container_overflow.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

intra_object_overflow: intra_object_overflow.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

alloca_oob: alloca_oob.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

double_free: double_free.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

invalid_free: invalid_free.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

new_delete_mismatch: new_delete_mismatch.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

dangling_ref: dangling_ref.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) -fsanitize-address-use-after-scope $< -o $@

stack_overflow: stack_overflow.cpp
	$(CXX) $(CXXFLAGS) $(ASAN) $< -o $@

shift_ubsan: shift.cpp
	$(CXX) $(CXXFLAGS) $(UBSAN) $< -o $@

misaligned_ubsan: misaligned.cpp
	$(CXX) $(CXXFLAGS) $(UBSAN) $< -o $@

.PHONY: clean
clean:
	rm -f bounds_* container_overflow intra_object_overflow \
	    alloca_oob double_free invalid_free new_delete_mismatch \
	    dangling_ref stack_overflow shift_ubsan misaligned_ubsan
```

---

## Final checklist for labs

* Build with both **ASan** and **UBSan** when relevant; many teams enable them together: `-fsanitize=address,undefined`.
* Keep `-fno-omit-frame-pointer` for accurate stacks.
* When chasing stack lifetime bugs, add `-fsanitize-address-use-after-scope` and `ASAN_OPTIONS=detect_stack_use_after_return=1`.
* Prefer **RAII** and **standard containers** to avoid manual memory.
* Write targeted **unit tests** that hit edge indices/sizes and run under sanitizers in CI.

That’s it — this doc mirrors your runs and adds compact fixes and why‑it‑fails reasoning for each case.

