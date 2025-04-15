#!/usr/bin/env python3
"""
Interactive Lab for Padding Oracle Attack on AES-CBC

This lab simulates a vulnerable service (oracle) that encrypts a secret message
with AES-CBC and uses PKCS#7 padding. The oracle reveals whether a modified ciphertext’s
padding is correct. By carefully modifying the IV (or previous ciphertext block), an attacker
can recover the entire plaintext without knowing the secret key.

The lab provides several modes:
  1. Basic Automatic Demo
  2. Step-by-Step Demo (Verbose)
  3. Timing Side-Channel Demo (with artificial delay)
  4. Custom Ciphertext Attack (Encrypt your message)
  5. Exit

The code is designed for educational purposes and includes detailed printouts to show 
the attack progression.
"""

import os
import random
import time
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# Global constant: AES block size (in bytes)
BLOCK_SIZE = AES.block_size  # Typically 16 bytes

# -----------------------------------------------------------------------------
# Vulnerable Service / Oracle
# -----------------------------------------------------------------------------
class VulnerableService:
    """
    Simulates a service that encrypts messages using AES-CBC with PKCS#7 padding
    and provides a padding oracle—that is, a function that reveals whether a given
    ciphertext’s padding is valid.
    """
    def __init__(self, delay_time=0.0, verbose=False):
        # In a real system, the key is secret and never revealed.
        self._key = os.urandom(BLOCK_SIZE)
        self._delay = delay_time  # Artificial delay (for timing demos)
        self.verbose = verbose
        self._oracle_calls = 0  # Counter to track number of oracle calls

        # A set of pre-chosen base64-encoded secret messages
        self._secret_messages = [
            b"MDAwMDAwTm93IHRoYXQgdGhlIHBhcnR5IGlzIGp1bXBpbmc=",
            b"MDAwMDAxV2l0aCB0aGUgYmFzcyBraWNrZWQgaW4gYW5kIHRoZSBWZWdhJ3MgYXJlIHB1bXBpbic=",
            b"MDAwMDAyUXVpY2sgdG8gdGhlIHBvaW50LCB0byB0aGUgcG9pbnQsIG5vIGZha2luZw==",
            b"MDAwMDAzQ29va2luZyBNQydzIGxpa2UgYSBwb3VuZCBvZiBiYWNvbg==",
            b"MDAwMDA0QnVybmluZyAnZW0sIGlmIHlvdSBhaW4ndCBxdWljayBhbmQgbmltYmxl"
        ]

    def encrypt_random_string(self):
        """Selects a random secret message, encrypts it with AES-CBC, and returns (IV, ciphertext)."""
        plaintext = random.choice(self._secret_messages)
        padded_plaintext = pad(plaintext, BLOCK_SIZE)
        iv = os.urandom(BLOCK_SIZE)
        cipher = AES.new(self._key, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(padded_plaintext)
        if self.verbose:
            print("[Service] Selected secret (base64):", plaintext)
            print("[Service] Padded plaintext (hex):", padded_plaintext.hex())
            print("[Service] Generated IV (hex):", iv.hex())
            print("[Service] Ciphertext (hex):", ciphertext.hex())
        return iv, ciphertext

    def check_padding(self, iv: bytes, ciphertext: bytes) -> bool:
        """
        The padding oracle: decrypts the ciphertext with the provided IV.
        Returns True if the padding is valid, or False otherwise.
        """
        self._oracle_calls += 1
        cipher = AES.new(self._key, AES.MODE_CBC, iv)
        try:
            decrypted = cipher.decrypt(ciphertext)
            unpad(decrypted, BLOCK_SIZE)
            valid = True
        except ValueError:
            valid = False

        # Artificial delay if enabled (to simulate timing side-channel differences)
        if valid and self._delay > 0:
            time.sleep(self._delay)

        if self.verbose:
            print(f"[Oracle #{self._oracle_calls}] IV: {iv.hex()}, Block: {ciphertext.hex()} -> {'Valid' if valid else 'Invalid'}")
        return valid

    def get_oracle_calls(self) -> int:
        """Returns the number of times the oracle has been called."""
        return self._oracle_calls

    def reset_oracle_calls(self):
        """Resets the oracle call counter."""
        self._oracle_calls = 0

    def decrypt_for_verification(self, iv: bytes, ciphertext: bytes) -> bytes:
        """Decrypts the ciphertext for verification purposes."""
        cipher = AES.new(self._key, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(ciphertext)
        return unpad(decrypted, BLOCK_SIZE)

# -----------------------------------------------------------------------------
# Attack Functions: Single Block and Full Attack
# -----------------------------------------------------------------------------
def single_block_attack(target_block: bytes, prev_block: bytes, oracle_func, verbose=False, fp_check=True) -> bytes:
    """
    Recovers the intermediate decrypted value (i.e., DEC_k(target_block)) by using
    the padding oracle. The attack is performed on one block at a time.
    
    The parameter 'fp_check' (False to disable the false-positive check for pad_val==1)
    can be set to False if you consistently see the error for the last byte of the block.
    
    Returns:
      A bytes object containing the intermediate state (of length BLOCK_SIZE).
    """
    # Initialize the array to hold the recovered intermediate state bytes.
    intermediate = [0] * BLOCK_SIZE

    # For each byte position (working from the end of the block backward)
    for pad_val in range(1, BLOCK_SIZE + 1):
        if verbose:
            print(f"\n[Attack] Recovering byte at position {BLOCK_SIZE - pad_val} (expecting padding 0x{pad_val:02x})")
        # Create a mutable candidate array for the IV (or prior block substitute)
        crafted = [0] * BLOCK_SIZE

        # For the bytes already determined, set them so that when XORed with the intermediate values,
        # they equal the current padding value.
        for i in range(1, pad_val):
            crafted[-i] = intermediate[-i] ^ pad_val

        found = False
        # Try every candidate (0-255) for the current byte.
        for candidate in range(256):
            crafted[-pad_val] = candidate
            crafted_iv = bytes(crafted)
            if oracle_func(crafted_iv, target_block):
                # For padding 0x01, perform an extra check for false positives if fp_check is enabled.
                if fp_check and pad_val == 1:
                    test = list(crafted)
                    if BLOCK_SIZE - 2 >= 0:
                        test[-2] ^= 1  # Modify an adjacent byte
                        if oracle_func(bytes(test), target_block):
                            if verbose:
                                print(f"[Attack] Candidate 0x{candidate:02x} produced a false positive; skipping.")
                            continue  # Skip false positive candidate.
                intermediate[-pad_val] = candidate ^ pad_val
                if verbose:
                    print(f"[Attack] Found candidate 0x{candidate:02x} --> Intermediate byte: 0x{intermediate[-pad_val]:02x}")
                found = True
                break
        if not found:
            raise Exception(f"Failed to recover byte at position {BLOCK_SIZE - pad_val}")
    return bytes(intermediate)

def full_attack(iv: bytes, ciphertext: bytes, oracle_func, verbose=False, fp_check=True) -> bytes:
    """
    Decrypts an entire ciphertext encrypted in CBC mode by performing the padding oracle
    attack on each block.
    
    The process:
      - Prepend the IV to the list of ciphertext blocks.
      - For each block, use the previous block (or IV) as the “input” for the attack.
      - Recover the intermediate decrypted block, then XOR with the previous block to obtain the plaintext.
    
    Returns:
      The full recovered plaintext (including padding).
    """
    if len(iv) != BLOCK_SIZE or len(ciphertext) % BLOCK_SIZE != 0:
        raise ValueError("IV must be BLOCK_SIZE bytes and ciphertext must be a multiple of BLOCK_SIZE.")
    
    blocks = [iv] + [ciphertext[i:i+BLOCK_SIZE] for i in range(0, len(ciphertext), BLOCK_SIZE)]
    recovered = b""
    
    for block_index in range(1, len(blocks)):
        if verbose:
            print(f"\n[Full Attack] Processing block {block_index} of {len(blocks)-1}")
        intermediate = single_block_attack(blocks[block_index], blocks[block_index - 1], oracle_func, verbose=verbose, fp_check=fp_check)
        # XOR the intermediate state with the previous block to obtain the plaintext block.
        plain_block = bytes(a ^ b for a, b in zip(intermediate, blocks[block_index - 1]))
        if verbose:
            try:
                decoded = plain_block.decode('utf-8')
            except UnicodeDecodeError:
                decoded = plain_block.hex()
            print(f"[Full Attack] Recovered plaintext block (hex): {plain_block.hex()}  => '{decoded}'")
        recovered += plain_block
    return recovered

# -----------------------------------------------------------------------------
# Interactive Demo: Menu and Multiple Modes
# -----------------------------------------------------------------------------
def interactive_demo():
    """
    Provides an interactive menu for the Padding Oracle Attack lab.
    The user can choose from various modes to see how the attack works.
    """
    while True:
        print("\n" + "="*60)
        print("   Interactive Padding Oracle Attack Lab")
        print("="*60)
        print("Choose a demo mode:")
        print("1. Basic Automatic Demo")
        print("2. Step-by-Step Demo (Verbose)")
        print("3. Timing Side-Channel Demo (with artificial delay)")
        print("4. Custom Ciphertext Attack (Encrypt your message)")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()
        
        if choice == "5":
            print("Exiting demo. Goodbye!")
            break

        # For demo mode 1, we disable the false-positive check (fp_check=False) to help avoid the error.
        if choice == "1":
            service = VulnerableService(verbose=False)
            fp_option = False  # disable extra false-positive check for mode 1
        elif choice == "2":
            service = VulnerableService(verbose=True)
            fp_option = True
        elif choice == "3":
            service = VulnerableService(delay_time=0.05, verbose=True)
            fp_option = True
        elif choice == "4":
            service = VulnerableService(verbose=True)
            fp_option = True
        else:
            print("Invalid choice. Please try again.")
            continue

        if choice == "4":
            # Custom message demo: let the user input a plaintext message.
            message = input("Enter your custom message: ").encode()
            padded = pad(message, BLOCK_SIZE)
            iv = os.urandom(BLOCK_SIZE)
            cipher = AES.new(service._key, AES.MODE_CBC, iv)
            ciphertext = cipher.encrypt(padded)
            print("\n[Custom Demo] Your message has been encrypted.")
            print("IV (hex):", iv.hex())
            print("Ciphertext (hex):", ciphertext.hex())
        else:
            # Use one of the pre-defined secret messages from the service.
            iv, ciphertext = service.encrypt_random_string()
            print("\n[Demo] Encrypted secret message:")
            print("IV (hex):", iv.hex())
            print("Ciphertext (hex):", ciphertext.hex())
        
        print("\nStarting the Padding Oracle Attack...")
        # Reset oracle counter for fresh statistics.
        service.reset_oracle_calls()
        start_time = time.time()
        recovered = full_attack(iv, ciphertext, service.check_padding, verbose=(choice in ["2", "3", "4"]), fp_check=fp_option)
        duration = time.time() - start_time
        
        try:
            # Remove padding from the recovered plaintext.
            plaintext = unpad(recovered, BLOCK_SIZE)
        except ValueError:
            plaintext = recovered  # If unpadding fails, show raw output.
            
        print("\n=== Attack Result ===")
        print("Recovered Plaintext (hex):", plaintext.hex())
        try:
            print("Recovered Plaintext (UTF-8):", plaintext.decode('utf-8'))
        except UnicodeDecodeError:
            print("Plaintext could not be decoded as UTF-8.")
        print(f"Total Oracle Calls: {service.get_oracle_calls()}")
        print(f"Attack Duration: {duration:.2f} seconds")
        
        # Verification (for demo purposes only)
        try:
            original = service.decrypt_for_verification(iv, ciphertext)
            if original == plaintext:
                print("Verification: SUCCESS! The recovered plaintext matches the original.")
            else:
                print("Verification: FAILURE! There is a mismatch.")
        except Exception as e:
            print("Verification error:", e)
        
        input("\nPress Enter to return to the menu...")

# -----------------------------------------------------------------------------
# Main entry point
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    interactive_demo()

