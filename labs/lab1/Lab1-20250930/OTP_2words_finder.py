#!/usr/bin/env python3
# Trouve paires de mots 7 lettres dont XOR donne la même valeur que XOR des deux hex fournis.

import binascii

HEX1 = "2e1a24439af3ae"
HEX2 = "231e204080f3a0"
TARGET = bytes(a ^ b for a, b in zip(binascii.unhexlify(HEX1), binascii.unhexlify(HEX2)))

WORDS_FILE = "common-7-letter-words.txt"

def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))

def load_words(filename):
    words = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            w = line.strip("\n\r")
            if not w:
                continue
            b = w.encode("utf-8")
            if len(b) != len(TARGET):
                continue
            words.append((w, b))
    return words

def find_pairs(words):
    by_bytes = {b: w for w, b in words}
    found = set()
    results = []
    for w, b in words:
        candidate = xor_bytes(TARGET, b)
        if candidate in by_bytes:
            w2 = by_bytes[candidate]
            pair = tuple(sorted((w, w2)))
            if pair not in found:
                found.add(pair)
                results.append(pair)
    return results

def xor_words_hex(word1: str, word2: str) -> str:
    """Retourne le XOR de deux mots (de même longueur) en hexadécimal."""
    b1, b2 = word1.encode("utf-8"), word2.encode("utf-8")
    if len(b1) != len(b2):
        raise ValueError("Les mots doivent avoir la même longueur")
    return ''.join(f"{x ^ y:02x}" for x, y in zip(b1, b2))

def xor_hex(h1: str, h2: str) -> str:
    """Retourne le XOR de deux chaînes hexadécimales en hexadécimal."""
    b1, b2 = binascii.unhexlify(h1), binascii.unhexlify(h2)
    return ''.join(f"{x ^ y:02x}" for x, y in zip(b1, b2))

if __name__ == "__main__":
    words = load_words(WORDS_FILE)
    pairs = find_pairs(words)
    if not pairs:
        print("Aucune paire trouvée.")
    else:
        for a, b in pairs:
            print(f"{a}  <->  {b}")
            print(f"XOR de {a} et {b} :", xor_words_hex(a, b))
    print(f"XOR de {HEX1} et {HEX2} :", xor_hex(HEX1, HEX2))
