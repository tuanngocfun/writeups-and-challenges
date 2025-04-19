import hashlib
import os
import binascii
import sys

def compute_file_hash(filename):
    """
    Compute the hash h0 of a file using the described file authentication system.
    """
    BLOCK_SIZE = 1024  # 1KB blocks
    
    with open(filename, 'rb') as f:
        # Read the file content
        content = f.read()
    
    # Calculate the number of blocks
    num_blocks = (len(content) + BLOCK_SIZE - 1) // BLOCK_SIZE
    
    # Split the file into 1KB blocks
    blocks = []
    for i in range(num_blocks):
        start = i * BLOCK_SIZE
        end = min((i + 1) * BLOCK_SIZE, len(content))
        blocks.append(content[start:end])
    
    # Start from the last block
    current_hash = hashlib.sha256(blocks[-1]).digest()
    
    # Work backwards from the second-to-last block to the first
    for i in range(num_blocks - 2, -1, -1):
        block_with_hash = blocks[i] + current_hash
        current_hash = hashlib.sha256(block_with_hash).digest()
    
    # h0 is the final hash value
    return binascii.hexlify(current_hash).decode('ascii')

def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <video_file_path>")
        sys.exit(1)
    
    video_file = sys.argv[1]
    
    try:
        h0 = compute_file_hash(video_file)
        print(f"Hash h0 for {video_file}: {h0}")
        
        # Verify against known hash for lecture 28 video
        if "lecture_28.mp4" in video_file:
            known_hash = "03c08f4ee0b576fe319338139c045c89c3e8e9409633bea29442e21425006ea8"
            print(f"Expected hash: {known_hash}")
            print(f"Match: {'Yes' if h0 == known_hash else 'No'}")
    
    except FileNotFoundError:
        print(f"Error: File {video_file} not found")
        sys.exit(1)

if __name__ == "__main__":
    main()
