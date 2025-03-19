# Keystream XOR Encryptor

## Overview
This script implements a stream cipher encryption and decryption tool using keystream generation. It supports two keystream generation methods:
- **SHA-256-based keystream** (default, faster)
- **Linear Feedback Shift Register (LFSR)** (requires `pylfsr` library)

The encryption follows the XOR-based stream cipher principle, where the plaintext is XORed with a keystream to produce ciphertext, and decryption follows the same process in reverse.

---

## Features
- **Encrypt and decrypt messages** using a secret key
- **Supports two keystream methods**: `sha256` and `pylfsr`
- **Command-line interface (CLI)** for ease of use
- **Automatic self-tests** to verify correctness
- **Visual representation** of the encryption process
- **Detailed output for debugging**

---

## Requirements
- Python 3
- (Optional) `pylfsr` and `matplotlib` for LFSR keystream

### Install `pylfsr` (optional)
```bash
pip install pylfsr matplotlib
```

---

## Usage
Run the script with the following command:
```bash
python keystream_xor_encryptor.py <operation> <key> <text> [method]
```

### Parameters
| Parameter  | Description |
|------------|-------------|
| `<operation>` | `encrypt`, `decrypt`, or `test` |
| `<key>` | A secret key for encryption/decryption |
| `<text>` | If `encrypt`, the plaintext. If `decrypt`, the hex ciphertext. If `test`, leave empty. |
| `[method]` | Optional keystream method: `sha256` (default) or `pylfsr` |

---

## Examples

### **1. Encrypt a message using SHA-256 (default)**
```bash
python keystream_xor_encryptor.py encrypt "secretkey" "hello world"
```
**Example Output:**
```
=== STREAM CIPHER ENCRYPTION (SHA-256) ===
Result:
Plaintext: hello world
Ciphertext (hex): 9f2d4e3f28b9cd21...
Ciphertext (bytes): b'\x9f-N?(8\xb9\xcd!...'
```

### **2. Encrypt a message using LFSR**
```bash
python keystream_xor_encryptor.py encrypt "secretkey" "hello world" pylfsr
```
(*Requires `pylfsr` to be installed*)

### **3. Decrypt a message**
```bash
python keystream_xor_encryptor.py decrypt "secretkey" "9f2d4e3f28b9cd21..."
```
**Example Output:**
```
=== STREAM CIPHER DECRYPTION (SHA-256) ===
Result:
Ciphertext (hex): 9f2d4e3f28b9cd21...
Plaintext: hello world
```

### **4. Run self-tests**
```bash
python keystream_xor_encryptor.py test
```
This runs internal tests to verify that encryption and decryption work correctly.

---

## Troubleshooting
### **Error: pylfsr module not found**
```
Error: pylfsr method selected but module not available.
Please install with: pip install pylfsr matplotlib
```
✅ **Solution:** Install `pylfsr` and retry.
```bash
pip install pylfsr matplotlib
```

### **Error: Decryption produces incorrect output**
Ensure you are providing the **correct hex-encoded ciphertext**. Example:
```bash
python keystream_xor_encryptor.py decrypt "secretkey" "9f2d4e3f28b9cd21..."
```

---

## How It Works
- A **keystream** is generated using **SHA-256** or **LFSR**.
- The plaintext is **XORed** with the keystream to create the ciphertext.
- Decryption follows the same XOR process to recover the original plaintext.




