# 🔒 Hashing & PBKDF2 Exercise — Detailed Solution

This document presents the full explanation and analysis of the hashing exercise based on the provided two byte sequences.  
It covers **MD5 collisions, SHA-256 avalanche effect, PBKDF2 timing, and key takeaways**.

---

## 1. Input Analysis

- Both sequences (`seq1`, `seq2`) have length **128 bytes**.
- Difference: **6 bytes**, i.e. **6 bit flips** between them.

**Table: Input Difference**
- Bytes different: 6  
- Bits different: 6  

---

## 2. MD5 Results

- **MD5(seq1)** = `79054025255fb1a26e4bc422aef54eb4`  
- **MD5(seq2)** = `79054025255fb1a26e4bc422aef54eb4`  
- **Equality:** ✅ Same

### Explanation
- Despite the 6-bit difference, both sequences give the **same MD5 hash**.
- This is a **crafted collision pair** → demonstrates that **MD5 is broken** for collision resistance.

### Key Point
- **Collision resistance violated**: An attacker can find different inputs `x1 ≠ x2` such that **MD5(x1) = MD5(x2)**.
- **Practical meaning:** MD5 cannot be trusted for digital signatures, file integrity, or password hashing.

---

## 3. SHA-256 Results

- **SHA256(seq1)** = `8d12236e5c4ed9f4e790db4d868fd5c399df267e18ff65c1107c328228cffc98`  
- **SHA256(seq2)** = `b9fef2a8fc93b05e7701e97196fda6c4fbeea25ff8e64fdfee7015eca8fa617d`  
- **Equality:** ❌ Different

### Explanation
- Changing 6 bits causes **totally different outputs** → demonstrates **avalanche effect**.
- **SHA-256 remains secure** for collision resistance (no practical collision known).

---

## 4. PBKDF2-HMAC Experiments

Experiments used the sequences as “passwords” with various salts, iterations, and key lengths.

| Experiment | Iterations | dklen | PRF | Time (sec) |
|------------|------------|-------|-----|------------|
| seq1 / sha256 / 10k iters / 32B | 10,000 | 32 | HMAC-SHA256 | 0.0085 |
| seq1 / sha256 / 100k iters / 32B | 100,000 | 32 | HMAC-SHA256 | 0.1091 |
| seq1 / sha256 / 100k iters / 32B (different salt) | 100,000 | 32 | HMAC-SHA256 | 0.0893 |
| seq1 / md5 / 100k iters / 32B | 100,000 | 32 | HMAC-MD5 | 0.1137 |
| seq2 / sha256 / 100k iters / 32B | 100,000 | 32 | HMAC-SHA256 | 0.0867 |
| seq1 / sha256 / 200k iters / 32B | 200,000 | 32 | HMAC-SHA256 | 0.1735 |
| seq1 / sha256 / 100k iters / 64B | 100,000 | 64 | HMAC-SHA256 | 0.1652 |

### Observations
- **Iterations ↑ ⇒ Time ↑** (near-linear scaling).  
  - 10k → 0.0085s, 100k → 0.109s, 200k → 0.173s.  
- **Salt change ⇒ Output changes, time same.**  
  - Purpose: prevents rainbow table & user-to-user collisions.  
- **dklen ↑ ⇒ More time needed**.  
  - 32B → 0.109s; 64B → 0.165s.  
- **PRF choice**: MD5 vs SHA-256 times similar, but **MD5 not secure**.

---

## 5. Critical Takeaways

### 🟢 Do
- Use **SHA-256 or SHA-512** as hash primitive.  
- Always include **unique random salt**.  
- Choose **iterations** so that hashing takes ~100–250ms per login.  
- Prefer **memory-hard KDFs** (Argon2id, scrypt) for modern systems.

### 🔴 Don’t
- Don’t use **MD5** (broken for collisions).  
- Don’t rely only on **dklen** for security.  
- Don’t assume a fixed iteration count stays safe forever → reevaluate over time.

---

## 6. Reflection & Counterpoints

- **Assumption:** “100k iterations is enough.”  
  - ❌ Wrong long-term; hardware gets faster → update parameters.  
- **Assumption:** “Longer dklen makes brute force harder.”  
  - ❌ Wrong; dklen only increases key size, not brute-force difficulty.  
- **Alternative perspective:** Memory-hard KDFs (Argon2id) directly **penalize GPU/ASIC attacks**, unlike PBKDF2.  
- **Test of reasoning:** Results show iteration scaling is **linear**, and salt affects only the derived key, not the runtime.

---

## 7. Files

- [`hashing_exercise_summary.csv`](hashing_exercise_summary.csv)  
- [`pbkdf2_experiments.csv`](pbkdf2_experiments.csv)

