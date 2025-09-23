# MD5 Collision ELF Demo — Reproduction Pack

This folder contains everything you need to verify the result on your side.

## How it was built

1. Compiled `show_sum.c` with: `gcc -O0 -no-pie -fno-pic -o show_sum show_sum.c`
2. Located symbol `hero` using `nm -n show_sum`, mapped to file offset via `readelf -S -W`.
3. Chose a 64-byte–aligned 128B window inside `hero` at file offset `12352`.
4. Ran md5collgen with the file **prefix** up to that window (`./md5collgen -p prefix -o pfull qfull`).
5. Formed the two binaries by appending the same `suffix` to each:
   - `good.exe = pfull || suffix`
   - `evil.exe = qfull || suffix`
6. Verified both MD5 hashes are identical, but program outputs differ.

## Quick verify

```bash
md5sum good.exe evil.exe
./good.exe
./evil.exe
```

See `final_run_report.json` for exact offsets, MD5, and stdout captures.

## Files
- `show_sum.c` — source
- `orig_show_sum.exe` — original ELF before collision
- `prefix` / `suffix` — split of the ELF around the 128B collision window
- `P.bin` / `Q.bin` — the two 128B colliding blocks
- `pfull` / `qfull` — `prefix||P` and `prefix||Q`
- `good.exe` / `evil.exe` — final binaries (MD5-equal, behavior different)
- `final_run_report.json` — run log
