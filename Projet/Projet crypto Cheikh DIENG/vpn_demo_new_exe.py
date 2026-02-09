# vpn_demo.py
# Simulation des algorithmes cryptographiques d'un VPN
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

def generate_key_pair():
    """Simule la génération de clés asymétriques pour l'échange (ex: ECDH)"""
    private_key = ec.generate_private_key(ec.SECP384R1())
    public_key = private_key.public_key()
    return private_key, public_key

def derive_shared_key(private_key, peer_public_key):
    """Simule l'accord sur une clé secrète partagée (Handshake VPN)"""
    shared_key = private_key.exchange(ec.ECDH(), peer_public_key)
    # On dérive une clé symétrique utilisable pour AES (32 bytes)
    derived_key = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b'handshake data',
    ).derive(shared_key)
    return derived_key

def vpn_tunnel_encrypt(key, plaintext_data):
    """Simule l'encapsulation et le chiffrement (AES-GCM)"""
    aes = AESGCM(key)
    nonce = os.urandom(12) # Numéro unique pour ce paquet
    ciphertext = aes.encrypt(nonce, plaintext_data, None)
    return nonce, ciphertext

def vpn_tunnel_decrypt(key, nonce, ciphertext):
    """Simule la décapsulation et le déchiffrement à l'arrivée"""
    aes = AESGCM(key)
    try:
        plaintext = aes.decrypt(nonce, ciphertext, None)
        return plaintext
    except Exception as e:
        return None

# --- SCÉNARIO DE DÉMONSTRATION ---
print("--- DÉBUT DE LA SIMULATION VPN ---")

# 1. Initialisation (Client et Serveur génèrent leurs clés)
print("\n[1] Initialisation des clés (ECDH)...")
client_priv, client_pub = generate_key_pair()
server_priv, server_pub = generate_key_pair()
print("Clés générées pour Client et Serveur.")

# 2. Handshake (Échange de clés pour créer le tunnel)
print("\n[3] Handshake : Calcul de la clé secrète partagée...")
client_shared_secret = derive_shared_key(client_priv, server_pub)
server_shared_secret = derive_shared_key(server_priv, client_pub)

if client_shared_secret == server_shared_secret:
    print(f"Succès ! Tunnel établi. Clé partagée : {client_shared_secret.hex()[:10]}...")
else:
    print("Erreur de handshake.")
    exit()

# 3. Transfert de données sécurisé
message = b"Ceci est un mot de passe secret transitant par le VPN."
print(f"\n[2] Envoi de données : '{message.decode()}'")

# Chiffrement (Client -> Serveur)
nonce, encrypted_packet = vpn_tunnel_encrypt(client_shared_secret, message)
print(f"Paquet chiffré qui transite sur internet : {encrypted_packet.hex()[:20]}...")

# 4. Réception et Déchiffrement
print("\n[4] Réception par le serveur...")
decrypted_message = vpn_tunnel_decrypt(server_shared_secret, nonce, encrypted_packet)

print(f"Message déchiffré : '{decrypted_message.decode()}'")
print("\n--- FIN DE LA SIMULATION ---")