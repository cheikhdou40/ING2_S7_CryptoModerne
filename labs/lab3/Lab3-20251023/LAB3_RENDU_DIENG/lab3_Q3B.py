# mitm_2des_partial.py

import struct

from Crypto.Cipher import DES

from time import time



# --- exemple de parametres ---

known32 = 0xabcdabcd             # 32 bits connus (valeur entière)

# P et C (blocs 8 bytes)

P = bytes.fromhex("0123456789abcdef")

C = bytes.fromhex("89abcdef01234567")

# -----------   ------------------



def make_56bit_from_parts(known32, low24):

    """Compose une valeur 56-bit à partir de known32 (32 bits MSB) et low24 (24 bits LSB)."""

    return (known32 << 24) | (low24 & 0xFFFFFF)



def add_parity_bits_56_to_64(k56):

    """Transforme un entier 56-bit en 8-octets DES key (ajoute bits de parité impairs)."""

    out = 0

    for i in range(8):

        # prendre 7 bits (MSB first)

        seven = (k56 >> (7*(7-i))) & 0x7F  # extrait 7 bits d'un bloc

        byte = seven << 1

        # calculer bit de parité impair

        if bin(byte).count("1") % 2 == 0:

            byte |= 1

        out = (out << 8) | (byte & 0xFF)

    return out.to_bytes(8, 'big')



# Build table: map interm_value -> list of low24 K1 candidates

table = dict()

t0 = time()

limit = 1 << 24

for k1_low in range(limit):

    k56 = make_56bit_from_parts(known32, k1_low)

    key_bytes = add_parity_bits_56_to_64(k56)

    des = DES.new(key_bytes, DES.MODE_ECB)

    interm = des.encrypt(P)

    # stocker (on peut stocker premier candidat ; si collisions on garde liste)

    table.setdefault(interm, []).append(k1_low)

t1 = time()

print("Table built: entries =", len(table), " time(s)=", t1-t0)



# Recherche K2 candidates

candidates = []

t0 = time()

for k2_low in range(limit):

    k56 = make_56bit_from_parts(known32, k2_low)

    key_bytes = add_parity_bits_56_to_64(k56)

    des = DES.new(key_bytes, DES.MODE_ECB)

    interm2 = des.decrypt(C)

    if interm2 in table:

        for k1_low in table[interm2]:

            candidates.append((k1_low, k2_low))

t1 = time()

print("Search done. found:", len(candidates), " time(s)=", t1-t0)



# Vérifier les candidats sur une seconde paire (si disponible) pour éliminer les faux positifs

# ...

print("Candidates sample (k1_low, k2_low):", candidates[:10])



