from Crypto.Cipher import AES

IV_HEX = "a0471b2f5545b0cf879e63c4adbd8620"
C1_HEX = "3d523cf82eb7d9dde4ea531fc414d9d7"

iv = bytes.fromhex(IV_HEX)
c1 = bytes.fromhex(C1_HEX)
target = b"%PDF"

print("Recherche de la clé...")
with open("keys.txt", "r") as f:
    for count, line in enumerate(f):
        parts = line.strip().split(":")
        key = bytes.fromhex(parts[1])
        
        # Déchiffrement
        cipher = AES.new(key, AES.MODE_ECB)
        decrypted = cipher.decrypt(c1)
        p1 = bytes([a ^ b for a, b in zip(decrypted, iv)])
        
        if p1.startswith(target):
            print(f"\n[!!!] SUCCÈS [!!!]")
            print(f"Timestamp : {parts[0]}")
            print(f"Clé trouvée : {parts[1]}")
            exit()
        
        if count % 100000 == 0:
            print(f"Progression : {count} clés testées...")

print("\n[-] Toujours rien. Vérifiez si l'IV est inclus dans le fichier.")
