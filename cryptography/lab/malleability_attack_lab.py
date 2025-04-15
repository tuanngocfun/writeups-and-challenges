import os
import hmac, hashlib

def xor_bytes(data: bytes, key: bytes) -> bytes:
    """Basic XOR function for OTP."""
    print("DEBUG: Inside xor_bytes - preparing to XOR") # Add this
    result = bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])
    print("DEBUG: Inside xor_bytes - XOR complete") # Add this
    return result

# 1. Original message
plaintext = b"From: Bob, Transfer $1000 to Alice"
print("Original plaintext:", plaintext.decode())

# 2. Generate a random OTP key (same length as message)
#    NOTE: The prompt specified a key length of 34 bytes, which matches the plaintext.
#    Using os.urandom(len(plaintext)) ensures this.
key = os.urandom(len(plaintext))
print("Key length:", len(key), "bytes") # Should print 34

# 3. Encrypt
ciphertext = xor_bytes(plaintext, key)
print("Ciphertext (hex):", ciphertext.hex())

# 4. Decrypt to verify
decrypted = xor_bytes(ciphertext, key)
print("Decrypted:", decrypted.decode())
print()

# ------------------------------------------------------
# HACKER ATTACK SIMULATION
# ------------------------------------------------------

# Hacker's goal: change "Bob" -> "Eve", and "Alice" -> "Mallory"
# Position info (based on original message):
# "Bob" starts at byte 6, "Alice" starts at byte 29

original = b"From: Bob, Transfer $1000 to Alice"
target = b"From: Eve, Transfer $1000 to Mallory"

# Ensure target has the same length as original for simple XOR delta
if len(original) != len(target):
    print("Warning: Original and target lengths differ. Padding/truncating target for delta.")
    # Basic padding/truncating - might not be ideal for all scenarios
    target = target.ljust(len(original), b'\0')[:len(original)]


# Step 1: Compute delta (i.e. what needs to change)
# Delta = Original Plaintext XOR Target Plaintext
delta = bytes([o ^ t for o, t in zip(original, target)])
print("Delta (hex):", delta.hex())

# Step 2: Apply delta to ciphertext — simulate attack
# Tampered Ciphertext = Original Ciphertext XOR Delta
# Why this works: T_C = C ^ Delta = (P ^ K) ^ (P ^ T) = P ^ K ^ P ^ T = K ^ T
tampered_ciphertext = bytes([c ^ d for c, d in zip(ciphertext, delta)])
print("Tampered ciphertext (hex):", tampered_ciphertext.hex())

# Step 3: Victim decrypts tampered ciphertext with the original key
# Decrypt(T_C, K) = T_C ^ K = (K ^ T) ^ K = K ^ T ^ K = T
tampered_plaintext = xor_bytes(tampered_ciphertext, key)

print("\n--- ATTACK RESULTS ---")
print("Original plaintext:", plaintext.decode())
print("Target plaintext:  ", target.decode().rstrip('\0')) # Show the intended target
print("Tampered plaintext:", tampered_plaintext.decode()) # Should match target

# Check if the attack was successful
attack_successful = (tampered_plaintext == target)
print("Attack successful:", attack_successful)
print()

# ------------------------------------------------------
# EXTENSION: INTEGRITY PROTECTION
# ------------------------------------------------------
print("\n--- INTEGRITY PROTECTION ---")

# Use a separate key for HMAC for better security practice
# (though using the OTP key works for this demo)
# hmac_key = os.urandom(32) # Example of a separate key
hmac_key = key # Using OTP key for simplicity in this example

# Calculate authentication tag for original message (using the original plaintext)
auth_tag = hmac.new(hmac_key, plaintext, hashlib.sha256).hexdigest()
print("Original auth tag (for original plaintext):", auth_tag)

# Victim receives: tampered_ciphertext and auth_tag (calculated by sender for original plaintext)
# Victim first decrypts:
received_plaintext = xor_bytes(tampered_ciphertext, key) # This is the tampered_plaintext
print("Victim decrypted plaintext:", received_plaintext.decode())

# Victim then calculates the HMAC of the *decrypted* message they got:
received_tag = hmac.new(hmac_key, received_plaintext, hashlib.sha256).hexdigest()
print("Calculated tag for received plaintext:", received_tag)

# Victim compares the received tag (calculated by sender on original plaintext)
# with the tag they calculated on the decrypted (tampered) plaintext.
print("Tags match?", auth_tag == received_tag)
print("Integrity check:", "PASSED" if auth_tag == received_tag else "FAILED - MESSAGE TAMPERED!")
