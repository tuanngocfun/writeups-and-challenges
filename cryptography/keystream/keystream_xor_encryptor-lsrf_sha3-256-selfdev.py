#!/usr/bin/env python3
import sys
import binascii
import struct

# Optional: for visualization (only used in the LFSR method)
try:
    import matplotlib.pyplot as plt
    HAVE_MATPLOTLIB = True
except ImportError:
    HAVE_MATPLOTLIB = False

###############################################################################
#  SHA-3 / KECCAK IMPLEMENTATION
###############################################################################

class SHA3:
    KECCAK_ROUNDS = 24

    # Keccak round constants
    KECCAK_ROUND_CONSTANTS = [
        0x0000000000000001, 0x0000000000008082, 0x800000000000808a,
        0x8000000080008000, 0x000000000000808b, 0x0000000080000001,
        0x8000000080008081, 0x8000000000008009, 0x000000000000008a,
        0x0000000000000088, 0x0000000080008009, 0x000000008000000a,
        0x000000008000808b, 0x800000000000008b, 0x8000000000008089,
        0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
        0x000000000000800a, 0x800000008000000a, 0x8000000080008081,
        0x8000000000008080, 0x0000000080000001, 0x8000000080008008
    ]

    # Rotation offsets
    ROTATION_OFFSETS = [
         1,  3,  6, 10, 15, 21, 28, 36, 45, 55,  2, 14,
        27, 41, 56,  8, 25, 43, 62, 18, 39, 61, 20, 44
    ]

    # Pi lane mapping
    PI_LANE_MAP = [
        10, 7, 11, 17, 18, 3, 5, 16, 8, 21, 24, 4,
        15, 23, 19, 13, 12, 2, 20, 14, 22, 9, 6, 1
    ]

    def __init__(self, hash_bit_len):
        # Initialize the state (5x5 matrix of 64-bit words)
        self.state = [0] * 25
        self.hash_byte_len = hash_bit_len // 8
        self.rate_bytes = 200 - (2 * self.hash_byte_len)  # capacity = 2*hash_byte_len (in bytes)
        self.buffer = bytearray()

    def _rotl64(self, x, y):
        """64-bit left rotation."""
        return ((x << y) | (x >> (64 - y))) & 0xFFFFFFFFFFFFFFFF

    def _keccak_f(self):
        """The Keccak-f permutation on the state."""
        lanes = self.state.copy()

        for round_idx in range(self.KECCAK_ROUNDS):
            # Theta step
            C = [lanes[x] ^ lanes[x+5] ^ lanes[x+10] ^ lanes[x+15] ^ lanes[x+20] for x in range(5)]
            D = [C[(x+4) % 5] ^ self._rotl64(C[(x+1) % 5], 1) for x in range(5)]
            lanes = [lanes[i] ^ D[i % 5] for i in range(25)]

            # Rho and Pi steps
            x = lanes[1]
            for i in range(24):
                j = self.PI_LANE_MAP[i]
                temp = lanes[j]
                lanes[j] = self._rotl64(x, self.ROTATION_OFFSETS[i])
                x = temp

            # Chi step
            for y_base in range(0, 25, 5):
                temp = [lanes[y_base + x] for x in range(5)]
                for x in range(5):
                    lanes[y_base + x] ^= ((~temp[(x+1) % 5]) & temp[(x+2) % 5])

            # Iota step
            lanes[0] ^= self.KECCAK_ROUND_CONSTANTS[round_idx]

        self.state = lanes

    def update(self, data):
        """Update the state with more data."""
        self.buffer += data if isinstance(data, bytes) else data.encode()

        while len(self.buffer) >= self.rate_bytes:
            block, self.buffer = self.buffer[:self.rate_bytes], self.buffer[self.rate_bytes:]
            # XOR block into state (process 64-bit words)
            for i in range(len(block) // 8):
                word = struct.unpack("<Q", block[i*8:i*8+8].ljust(8, b'\x00'))[0]
                self.state[i] ^= word
            self._keccak_f()

    def finalize(self):
        """Finalize the hash and output the digest."""
        # SHA-3 padding: append domain separator (0x06) then pad with 10*1
        domain_separator = b'\x06'
        self.buffer += domain_separator

        padding_len = self.rate_bytes - (len(self.buffer) % self.rate_bytes)
        if padding_len > 0:
            self.buffer += b'\x00' * (padding_len - 1) + b'\x80'

        # Process final block(s)
        for i in range(0, len(self.buffer), self.rate_bytes):
            block = self.buffer[i:i+self.rate_bytes].ljust(self.rate_bytes, b'\x00')
            for j in range(self.rate_bytes // 8):
                word = struct.unpack("<Q", block[j*8:j*8+8])[0]
                self.state[j] ^= word
            if i + self.rate_bytes < len(self.buffer):
                self._keccak_f()

        self._keccak_f()

        # Squeeze output from the state
        hash_bytes = bytearray()
        i = 0
        remaining = self.hash_byte_len
        while remaining > 0:
            to_take = min(8, remaining)
            lane_bytes = struct.pack("<Q", self.state[i])[:to_take]
            hash_bytes += lane_bytes
            remaining -= to_take
            i += 1
            if i % (self.rate_bytes // 8) == 0 and remaining > 0:
                self._keccak_f()
                i = 0
        return bytes(hash_bytes)

def sha3_256(data):
    """Compute SHA3-256 hash of data."""
    sha3 = SHA3(256)
    sha3.update(data)
    return sha3.finalize()

###############################################################################
#  SHAKE FUNCTIONALITY (Extendable-Output Functions)
###############################################################################

class SHAKE:
    def __init__(self, security_bits):
        # Initialize with proper capacity (capacity = 2*security_bits)
        self.sha3 = SHA3(security_bits)
        self.finalized = False
        self.buffer = bytearray()
        self.security_bits = security_bits

    def update(self, data):
        if self.finalized:
            raise ValueError("Cannot update after finalization")
        self.sha3.update(data)

    def finalize(self):
        if not self.finalized:
            # SHAKE domain separator is 0x1F (different from SHA-3's 0x06)
            self.sha3.buffer += b'\x1F'
            padding_len = self.sha3.rate_bytes - (len(self.sha3.buffer) % self.sha3.rate_bytes)
            if padding_len > 0:
                self.sha3.buffer += b'\x00' * (padding_len - 1) + b'\x80'
            for i in range(0, len(self.sha3.buffer), self.sha3.rate_bytes):
                block = self.sha3.buffer[i:i+self.sha3.rate_bytes].ljust(self.sha3.rate_bytes, b'\x00')
                for j in range(self.sha3.rate_bytes // 8):
                    word = struct.unpack("<Q", block[j*8:j*8+8])[0]
                    self.sha3.state[j] ^= word
                self.sha3._keccak_f()
            self.sha3.buffer = bytearray()
            self.finalized = True

    def read(self, length):
        if not self.finalized:
            self.finalize()
        while len(self.buffer) < length:
            # "Squeeze" more data from the state
            for i in range(min(25, self.sha3.rate_bytes // 8)):
                self.buffer += struct.pack("<Q", self.sha3.state[i])
            self.sha3._keccak_f()
        result, self.buffer = self.buffer[:length], self.buffer[length:]
        return bytes(result)

def shake128(data, length):
    """Compute SHAKE128 output of given length."""
    shake = SHAKE(128)
    shake.update(data)
    return shake.read(length)

def shake256(data, length):
    """Compute SHAKE256 output of given length."""
    shake = SHAKE(256)
    shake.update(data)
    return shake.read(length)

###############################################################################
#  LFSR (Linear Feedback Shift Register) IMPLEMENTATION – USED BY PYLFSR
###############################################################################

class LFSR:
    def __init__(self, fpoly, initstate, verbose=False, counter_start_zero=True):
        """
        fpoly: list of tap positions (1-indexed). e.g. [5,4,3,2]
        initstate: list of bits (length n). e.g. [0,0,0,1,0]
        """
        self.fpoly = fpoly
        self.state = initstate[:]  # copy of initial state
        self.verbose = verbose
        self.count = 0 if counter_start_zero else 1
        self.seq = []  # output sequence bits
        self.outbit = None

    def next(self):
        # Compute feedback as XOR of tapped bits.
        feedback = 0
        for tap in self.fpoly:
            feedback ^= self.state[tap - 1]
        # The output bit is chosen as the last bit of the state.
        self.outbit = self.state[-1]
        self.seq.append(self.outbit)
        # Shift the register and insert feedback at the beginning.
        self.state = [feedback] + self.state[:-1]
        self.count += 1
        if self.verbose:
            print(f"{self.count}\t{self.state}\t{self.outbit}\t{self.seq}")
        return self.outbit

    def info(self):
        print("LFSR configuration:")
        print("  Tap positions (1-indexed):", self.fpoly)
        print("  Current state:", self.state)
        print("  Cycle count:", self.count)

    def Viz(self, title='My LFSR'):
        if not HAVE_MATPLOTLIB:
            print("matplotlib is not available; cannot visualize.")
            return
        plt.figure()
        plt.title(title)
        plt.plot(range(len(self.seq)), self.seq, marker='o')
        plt.xlabel('Iteration')
        plt.ylabel('Output bit')
        plt.show()

###############################################################################
#  KEYSTREAM GENERATION METHODS
###############################################################################

def generate_keystream_sha3(key, length, nonce=None):
    if nonce is None:
        nonce = b"\x00" * 8
    # Initial state: hash(key + nonce) using SHA3-256
    initial_state = sha3_256(key.encode() + nonce)
    keystream = bytearray()
    current_state = initial_state
    # Generate as many 32-byte blocks as needed
    for i in range((length + 31) // 32):
        current_state = sha3_256(current_state + str(i).encode())
        keystream.extend(current_state)
    return keystream[:length]

def generate_keystream_shake(key, length, nonce=None, security_bits=128):
    if nonce is None:
        nonce = b"\x00" * 8
    if security_bits == 128:
        keystream = shake128(key.encode() + nonce, length)
    else:  # Use SHAKE256 for higher security
        keystream = shake256(key.encode() + nonce, length)
    return keystream

def generate_keystream_pylfsr(key, length, nonce=None, fpoly=[5,4,3,2],
                              initstate=[0,0,0,1,0],
                              visualize=True, do_plot=False):
    if nonce is None:
        nonce = b"\x00" * 8
    # Create a dynamic initial state by hashing (key + nonce) with SHA3-256
    hashed = sha3_256(key.encode() + nonce)
    first_byte = hashed[0]
    # Extract the most significant 5 bits from first_byte
    dynamic_bits = [(first_byte >> i) & 1 for i in range(7, 2, -1)]
    # Combine with fixed initstate via XOR
    initstate = [a ^ b for a, b in zip(initstate, dynamic_bits)]
    # Create LFSR instance
    L = LFSR(fpoly=fpoly, initstate=initstate, verbose=visualize, counter_start_zero=True)
    if visualize:
        print("=== LFSR INFO ===")
        L.info()
        print("\nrepr(L):", repr(L))
        print("\n----- INITIAL STATE -----")
        print(L)
        print("-" * 50)
        print("count \t state \t outbit \t seq")
        print("-" * 50)
    out_bits = []
    # Generate length*8 bits
    for _ in range(length * 8):
        out_bits.append(L.next())
    if visualize:
        print("-" * 50)
        print("Final state:", L.state, " count =", L.count)
        print("Full bit sequence so far:", L.seq)
    if do_plot:
        print("\nVisualizing LFSR (static plot)...")
        L.Viz(title='My LFSR')
    keystream = bytearray()
    # Pack bits into bytes
    for i in range(length):
        val = 0
        for b in range(8):
            val = (val << 1) | out_bits[i*8 + b]
        keystream.append(val)
    return keystream

def generate_keystream(key, length, nonce=None, method=None):
    if method is None:
        method = 'sha3'  # Default method is SHA3-256
    if method == 'sha3':
        print("\nKeystream generation method: SHA3-256")
        return generate_keystream_sha3(key, length, nonce)
    elif method == 'shake128':
        print("\nKeystream generation method: SHAKE128")
        return generate_keystream_shake(key, length, nonce, 128)
    elif method == 'shake256':
        print("\nKeystream generation method: SHAKE256")
        return generate_keystream_shake(key, length, nonce, 256)
    elif method == 'pylfsr':
        print("\nKeystream generation method: self-implemented LFSR")
        return generate_keystream_pylfsr(key, length, nonce,
                                         fpoly=[5,4,3,2],
                                         initstate=[0,0,0,1,0],
                                         visualize=True,
                                         do_plot=False)
    else:
        raise ValueError(f"Unknown keystream generation method: {method}")

###############################################################################
#  DIAGRAM PRINTING FUNCTIONS (UPDATED TO REMOVE REDUNDANT LINE)
###############################################################################

def print_state_diagram(text_length, method):
    print("\nStream Cipher Operation Diagram:")
    print("-------------------------------")
    print(f"Keystream method: {method}")
    print("      N")
    print("      │")
    print("      ▼")

    init_updates = "K ─→ Init"
    for i in range(text_length):
        init_updates += " ─→ Update"
    print(init_updates)

    # -- Removed the extra vertical line that caused redundancy --
    # Instead, we jump straight to XOR and vertical lines.

    xor_ops = "      │" + "       XOR" * text_length
    vertical_lines = "      │" + "        │" * text_length

    print(xor_ops)
    print(vertical_lines)

    plaintext_inputs = ""
    for i in range(text_length):
        if i == 0:
            plaintext_inputs += f"P_{i+1} ─→ │"
        else:
            plaintext_inputs += "        │"
    print(plaintext_inputs)

    print(vertical_lines)

    ciphertext_outputs = "      │" + "".join("        ▼" for _ in range(text_length))
    print(ciphertext_outputs)

    cipher_text = "      │" + "".join(f"       C_{i+1}" for i in range(text_length))
    print(cipher_text)

    print("-------------------------------")

def build_box(label, value):
    return [
        "┌─────────┐",
        f"│ {label:^7} │",
        f"│  {value:^5}  │",
        "└─────────┘"
    ]

def print_detailed_encryption_diagram(plaintext, keystream, ciphertext):
    num_blocks = len(plaintext)
    print("\nDetailed Stream Cipher Operation:")
    print("--------------------------------")
    plaintext_boxes = [build_box(f"P{i+1}", format(plaintext[i], '02x')) for i in range(num_blocks)]
    keystream_boxes = [build_box(f"KS{i+1}", format(keystream[i], '02x')) for i in range(num_blocks)]
    ciphertext_boxes = [build_box(f"C{i+1}", format(ciphertext[i], '02x')) for i in range(num_blocks)]

    print("Plaintext Boxes:")
    for row in range(4):
        print("   ".join(box[row] for box in plaintext_boxes))
    print()

    print("Keystream Boxes:")
    for row in range(4):
        print("   ".join(box[row] for box in keystream_boxes))
    print()

    print("Ciphertext Boxes:")
    for row in range(4):
        print("   ".join(box[row] for box in ciphertext_boxes))
    print("-" * 50)

###############################################################################
#  ENCRYPTION / DECRYPTION FUNCTIONS
###############################################################################

def encrypt(plaintext, key, nonce=None, method=None, verbose=True):
    if method is None:
        method = 'sha3'
    if isinstance(plaintext, str):
        plaintext_bytes = plaintext.encode()
    else:
        plaintext_bytes = plaintext

    if verbose:
        print_state_diagram(len(plaintext_bytes), method)

    keystream = generate_keystream(key, len(plaintext_bytes), nonce, method)
    ciphertext = bytearray()

    if verbose:
        print("\nEncryption process:")
        print("P_i ⊕ KS_i = C_i")
        print("--------------")

    for i, (p, k) in enumerate(zip(plaintext_bytes, keystream)):
        c = p ^ k
        ciphertext.append(c)
        if verbose:
            print(f"P_{i+1} ({format(p, '08b')}) ⊕ KS ({format(k, '08b')}) = C_{i+1} ({format(c, '08b')})")

    if verbose:
        print_detailed_encryption_diagram(plaintext_bytes, keystream, ciphertext)

    return bytes(ciphertext)

def decrypt(ciphertext, key, nonce=None, method=None, verbose=True):
    if method is None:
        method = 'sha3'

    keystream = generate_keystream(key, len(ciphertext), nonce, method)
    plaintext = bytearray()

    if verbose:
        print("\nDecryption process:")
        print("C_i ⊕ KS_i = P_i")
        print("--------------")

    for i, (c, k) in enumerate(zip(ciphertext, keystream)):
        p = c ^ k
        plaintext.append(p)
        if verbose:
            print(f"C_{i+1} ({format(c, '08b')}) ⊕ KS ({format(k, '08b')}) = P_{i+1} ({format(p, '08b')})")

    if verbose:
        print_detailed_encryption_diagram(plaintext, keystream, ciphertext)

    return bytes(plaintext)

###############################################################################
#  TESTING AND COMMAND LINE INTERFACE
###############################################################################

def run_tests():
    print("\n=== RUNNING TESTS ===")
    test_plaintext = "Hello, this is a test!"
    test_key = "secretkey"
    test_nonce = b"\x01\x02\x03\x04\x05\x06\x07\x08"

    print("Test 1: Encryption/Decryption with SHA3-256 keystream")
    ciphertext_sha3 = encrypt(test_plaintext, test_key, test_nonce, method='sha3', verbose=False)
    plaintext_sha3 = decrypt(ciphertext_sha3, test_key, test_nonce, method='sha3', verbose=False)
    assert plaintext_sha3.decode() == test_plaintext, "Decryption (SHA3-256) failed!"
    print("Test 1 PASSED.")

    print("\nTest 2: Encryption/Decryption with self-implemented LFSR keystream")
    ciphertext_lfsr = encrypt(test_plaintext, test_key, test_nonce, method='pylfsr', verbose=False)
    plaintext_lfsr = decrypt(ciphertext_lfsr, test_key, test_nonce, method='pylfsr', verbose=False)
    assert plaintext_lfsr.decode() == test_plaintext, "Decryption (LFSR) failed!"
    print("Test 2 PASSED.")

    print("\nOptionally, you could also test 'shake128' or 'shake256' methods.")
    print("All tests PASSED!\n")

def print_usage():
    print("Usage: python keystream_xor_encryptor.py <operation> <key> <text> [method]")
    print("  operation: 'encrypt', 'decrypt', 'test'")
    print("  key: encryption/decryption key (string)")
    print("  text: if 'encrypt', then plaintext; if 'decrypt', then hex ciphertext; if 'test', can be omitted")
    print("  [method]: 'sha3' (default), 'shake128', 'shake256', or 'pylfsr'")
    print("\nExample:")
    print("  python keystream_xor_encryptor.py encrypt 'secretkey' 'hello world' sha3")
    print("  python keystream_xor_encryptor.py decrypt 'secretkey' 'db6e3db34936d4d13e4123' sha3")
    print("  python keystream_xor_encryptor.py test")

def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    operation = sys.argv[1].lower()
    if operation == "test":
        run_tests()
        return

    if len(sys.argv) < 4:
        print_usage()
        return

    key = sys.argv[2]
    text = sys.argv[3]
    method = sys.argv[4].lower() if len(sys.argv) >= 5 else 'sha3'

    if method not in ['sha3', 'shake128', 'shake256', 'pylfsr']:
        print(f"Error: Unknown method '{method}'. Using default 'sha3'.")
        method = 'sha3'

    if operation == "encrypt":
        print(f"\n=== STREAM CIPHER ENCRYPTION ({method.upper()}) ===")
        ciphertext = encrypt(text, key, method=method)
        print("\nResult:")
        print(f"Plaintext: {text}")
        print(f"Ciphertext (hex): {binascii.hexlify(ciphertext).decode()}")
        print(f"Ciphertext (bytes): {ciphertext}")
    elif operation == "decrypt":
        print(f"\n=== STREAM CIPHER DECRYPTION ({method.upper()}) ===")
        try:
            ciphertext = binascii.unhexlify(text)
        except binascii.Error:
            print("Error: Ciphertext must be hex encoded")
            return
        plaintext = decrypt(ciphertext, key, method=method)
        print("\nResult:")
        print(f"Ciphertext (hex): {text}")
        print(f"Plaintext (bytes): {plaintext}")
        print(f"Plaintext: {plaintext.decode(errors='replace')}")
    else:
        print(f"Unknown operation: {operation}")
        print_usage()

if __name__ == "__main__":
    main()

