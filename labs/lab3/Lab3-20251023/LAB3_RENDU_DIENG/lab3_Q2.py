from Crypto.Cipher import AES, DES3
from time import time

# AES-128
aes_key = b'\x00'*16
aes = AES.new(aes_key, AES.MODE_ECB)
plain_aes = b'\x00'*16

# 3DES - exemple de clé NON dégénérée (trois sous-clés différentes)
des3_key = (
    b'\x01\x23\x45\x67\x89\xab\xcd\xef'
  + b'\xfe\xdc\xba\x98\x76\x54\x32\x10'
  + b'\x00\x11\x22\x33\x44\x55\x66\x77'
)
# 
des3_key = DES3.adjust_key_parity(des3_key)
des3 = DES3.new(des3_key, DES3.MODE_ECB)
plain3 = b'\x00'*8

def bench(cipher, plain, n=100000):
    t0 = time()
    for i in range(n):
        _ = cipher.encrypt(plain)
    t1 = time()
    return n/(t1-t0)

print("AES (enc/s):", bench(aes, plain_aes, n=200000))
print("3DES (enc/s):", bench(des3, plain3, n=200000))
