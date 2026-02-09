import sys

sys.stdout.reconfigure(encoding='utf-8')
 
def rc4_initialize(key):
    """Initializes the RC4 state (Key Scheduling Algorithm - KSA)."""
    S = list(range(256))  # S-box initialization
    j = 0
 
    # Key scheduling
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]  # Swap values in S
 
    return S
 
def rc4_generate_keystream(S, size):
    """Generates keystream (Pseudo-Random Generation Algorithm - PRGA)."""
    i = j = 0
    keystream = []
 
    for _ in range(size):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]  # Swap values
        keystream.append(S[(S[i] + S[j]) % 256])
 
    return bytes(keystream)  # Return keystream as bytes
 
def save_keystream_to_files(keystream, txt_filename="keystream.txt", bin_filename="keystream.bin"):
    """Saves keystream to TXT (hex) and BIN (raw bytes) files."""
   
    # Save keystream as HEX in a TXT file
    with open(txt_filename, "w") as txt_file:
        txt_file.write(keystream.hex())
 
    # Save keystream as raw bytes in a BIN file
    with open(bin_filename, "wb") as bin_file:
        bin_file.write(keystream)
 
    print(f" Keystream saved to '{txt_filename}' (HEX) and '{bin_filename}' (BIN).")
 
#  User Input
key = "MySecureKey"  # Define the RC4 key
keystream_size = 1100000  # Define the length of the keystream (e.g., 1024 bytes)
 
# Convert key to ASCII values
key_bytes = [ord(c) for c in key]
 
# Generate the keystream
S = rc4_initialize(key_bytes)  # Initialize RC4 S-box
keystream = rc4_generate_keystream(S, keystream_size)  # Generate keystream
 
# Save keystream to files
save_keystream_to_files(keystream)