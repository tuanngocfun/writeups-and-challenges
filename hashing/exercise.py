# Compute MD5, SHA-256, and PBKDF2-HMAC for two provided byte sequences,
# and measure differences + timing for various PBKDF2 parameters.

import hashlib, binascii, time, math
from collections import defaultdict
import pandas as pd
from caas_jupyter_tools import display_dataframe_to_user

# --- Input hex strings copied from the exercise (line breaks preserved) ---
seq1_hex = """
d131dd02c5e6eec4693d9a0698aff95c2fcab58712467eab4004583eb8fb7f895
5ad340609f4b30283e488832571415a085125e8f7cdc99fd91dbdf280373c5bd88
23e3156348f5bae6dacd436c919c6dd53e2b487da03fd02396306d248cda0e99f3
3420f577ee8ce54b67080a80d1ec69821bcb6a8839396f9652b6ff72a70
""".strip()

seq2_hex = """
d131dd02c5e6eec4693d9a0698aff95c2fcab50712467eab4004583eb8fb7f895
5ad340609f4b30283e4888325f1415a085125e8f7cdc99fd91dbd7280373c5bd88
23e3156348f5bae6dacd436c919c6dd53e23487da03fd02396306d248cda0e99f3
3420f577ee8ce54b67080280d1ec69821bcb6a8839396f965ab6ff72a70
""".strip()

# Remove whitespace/newlines safely for fromhex()
def parse_hex(multiline_hex: str) -> bytes:
    cleaned = "".join(ch for ch in multiline_hex if ch in "0123456789abcdefABCDEF")
    if len(cleaned) % 2 != 0:
        raise ValueError("Odd-length hex after cleanup")
    return bytes.fromhex(cleaned)

seq1 = parse_hex(seq1_hex)
seq2 = parse_hex(seq2_hex)

# --- Basic info & bitwise difference ---
def bit_diff(a: bytes, b: bytes) -> dict:
    maxlen = max(len(a), len(b))
    # Pad shorter with zeros for bitwise comparison (conceptual; inputs here are equal-length)
    a_p = a.ljust(maxlen, b"\x00")
    b_p = b.ljust(maxlen, b"\x00")
    byte_diffs = sum(1 for x, y in zip(a_p, b_p) if x != y)
    bit_diffs = sum((x ^ y).bit_count() for x, y in zip(a_p, b_p))
    return {"bytes_different": byte_diffs, "bits_different": bit_diffs}

diff_stats = bit_diff(seq1, seq2)

# --- Hashes ---
md5_1 = hashlib.md5(seq1).hexdigest()
md5_2 = hashlib.md5(seq2).hexdigest()
sha256_1 = hashlib.sha256(seq1).hexdigest()
sha256_2 = hashlib.sha256(seq2).hexdigest()

# --- PBKDF2 experiments ---
def run_pbkdf2(password: bytes, salt: bytes, iterations: int, dklen: int, algo: str):
    t0 = time.perf_counter()
    dk = hashlib.pbkdf2_hmac(algo, password, salt, iterations, dklen=dklen)
    t1 = time.perf_counter()
    return dk.hex(), (t1 - t0)

experiments = [
    # (label, password, salt, iterations, dklen, algo)
    ("seq1 / sha256 / 10k iters / 32B", seq1, b"NaCl", 10_000, 32, "sha256"),
    ("seq1 / sha256 / 100k iters / 32B", seq1, b"NaCl", 100_000, 32, "sha256"),
    ("seq1 / sha256 / 100k iters / 32B (different salt)", seq1, b"pepper", 100_000, 32, "sha256"),
    ("seq1 / md5    / 100k iters / 32B", seq1, b"NaCl", 100_000, 32, "md5"),
    ("seq2 / sha256 / 100k iters / 32B", seq2, b"NaCl", 100_000, 32, "sha256"),
    ("seq1 / sha256 / 200k iters / 32B", seq1, b"NaCl", 200_000, 32, "sha256"),
    ("seq1 / sha256 / 100k iters / 64B", seq1, b"NaCl", 100_000, 64, "sha256"),
]

rows = []
for label, pwd, salt, iters, dklen, algo in experiments:
    digest_hex, seconds = run_pbkdf2(pwd, salt, iters, dklen, algo)
    rows.append({
        "experiment": label,
        "salt": salt.hex(),
        "iterations": iters,
        "dklen": dklen,
        "prf": f"HMAC-{algo.upper()}",
        "derived_key_hex": digest_hex,
        "time_sec": round(seconds, 4),
    })

df = pd.DataFrame(rows)

# Summaries for quick comparison
summary = {
    "seq1_len_bytes": len(seq1),
    "seq2_len_bytes": len(seq2),
    "bytes_different": diff_stats["bytes_different"],
    "bits_different": diff_stats["bits_different"],
    "MD5(seq1)": md5_1,
    "MD5(seq2)": md5_2,
    "MD5_equal?": md5_1 == md5_2,
    "SHA256(seq1)": sha256_1,
    "SHA256(seq2)": sha256_2,
    "SHA256_equal?": sha256_1 == sha256_2,
}

summary_df = pd.DataFrame([summary])

# Display
display_dataframe_to_user("Hashing Exercise — Summary", summary_df)
display_dataframe_to_user("PBKDF2 Experiments — Detailed Results", df)

# Also save CSVs for offline reference
summary_df.to_csv("/mnt/data/hashing_exercise_summary.csv", index=False)
df.to_csv("/mnt/data/pbkdf2_experiments.csv", index=False)

# Provide file paths for user to download
print("Saved files:")
print("- /mnt/data/hashing_exercise_summary.csv")
print("- /mnt/data/pbkdf2_experiments.csv")

