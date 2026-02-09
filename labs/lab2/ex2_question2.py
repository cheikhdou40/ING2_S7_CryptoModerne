import random
import os

# ---------- Fonctions auxiliaires ----------
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def generate_blum_prime(bits):
    while True:
        p = random.getrandbits(bits) | 1
        if p % 4 == 3 and is_prime(p):
            return p

# ---------- Générateur BBS ----------
def bbs(num_bits, prime_bits=16, seed=None):
    p = generate_blum_prime(prime_bits)
    q = generate_blum_prime(prime_bits)
    while q == p:
        q = generate_blum_prime(prime_bits)
    n = p * q

    if seed is None:
        seed = random.randrange(2, n)
    while gcd(seed, n) != 1:
        seed = random.randrange(2, n)

    x = seed**2 % n
    bits = []
    for _ in range(num_bits):
        x = x**2 % n
        bits.append(x & 1)
    return bits, n, seed, p, q

# ---------- Sauvegarde ----------
def save_bits(bits, txt_file, bin_file):
    folder = os.path.dirname(txt_file)
    if not os.path.exists(folder):
        os.makedirs(folder)  # crée le dossier explicitement

    # fichier texte
    with open(txt_file, 'w') as f:
        f.write(''.join(str(b) for b in bits))
    # fichier binaire
    b = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for j in range(8):
            if i+j < len(bits):
                byte = (byte << 1) | bits[i+j]
            else:
                byte = (byte << 1)
        b.append(byte)
    with open(bin_file, 'wb') as f:
        f.write(b)

# ---------- Exemple ----------
if __name__ == "__main__":
    num_bits = 1000
    bits, n, seed, p, q = bbs(num_bits, prime_bits=16)

    print(f"n = {n}, seed = {seed}, p = {p}, q = {q}")
    print("Extrait des 100 premiers bits :", ''.join(str(b) for b in bits[:100]))

    # Chemins de fichiers
    txt_file = r"C:/Users/cheik/OneDrive/Documents/ING2_EFREI/S7/Cryptographie moderne/labs/lab2/bbs_bits.txt"
    bin_file = r"C:/Users/cheik/OneDrive/Documents/ING2_EFREI/S7/Cryptographie moderne/labs/lab2/bbs_bits.bin"
    # Création du dossier et sauvegarde
    save_bits(bits, txt_file, bin_file)
    print("Bits sauvegardés dans bbs_bits.txt et bbs_bits.bin")
