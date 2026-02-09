# Recherche des deux mots de 7 lettres chiffrés avec la même clé OTP
# Données :
#   C1 = 2e1a24439af3ae
#   C2 = 231e204080f3a0
# Objectif :
#   Trouver les mots P1 et P2 tels que P1 XOR P2 = C1 XOR C2

from itertools import combinations

# --- 1. Données de base ---
C1_hex = "2e1a24439af3ae"
C2_hex = "231e204080f3a0"

C1 = bytes.fromhex(C1_hex)
C2 = bytes.fromhex(C2_hex)

# XOR entre les deux chiffrés
xor_ct = bytes(a ^ b for a, b in zip(C1, C2))
print("XOR des deux chiffrés :", xor_ct.hex())

# --- 2. Chargement du dictionnaire ---
# Remplace ce petit échantillon par ton vrai dictionnaire (ex: /usr/share/dict/words)
# Le dictionnaire doit contenir des mots anglais (a-z uniquement)
words = [
    "capture", "network", "process", "support", "service",
    "control", "writing", "machine", "display", "another",
    "holiday", "general", "library", "chapter", "content",
    "natural", "special", "student", "problem", "section",
]

# On garde uniquement les mots de 7 lettres alphabétiques
words7 = [w.lower() for w in words if len(w) == 7 and w.isalpha()]

# --- 3. Fonction XOR ---
def xor_bytes(b1, b2):
    return bytes(x ^ y for x, y in zip(b1, b2))

# --- 4. Recherche des paires ---
for w1, w2 in combinations(words7, 2):
    b1, b2 = w1.encode(), w2.encode()
    if xor_bytes(b1, b2) == xor_ct:
        print("\n Correspondance trouvée :")
        print("Mot 1 :", w1)
        print("Mot 2 :", w2)

        # Calcul de la clé pour prouver
        key1 = xor_bytes(C1, b1)
        key2 = xor_bytes(C2, b2)
        print("\nClé dérivée depuis C1 :", key1.hex())
        print("Clé dérivée depuis C2 :", key2.hex())
        print("Les clés sont identiques :", key1 == key2)
        break
else:
    print("\n Aucune paire trouvée avec la liste fournie.")
