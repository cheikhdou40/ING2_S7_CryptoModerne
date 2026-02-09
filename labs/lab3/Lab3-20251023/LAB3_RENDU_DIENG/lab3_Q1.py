# bench_des.py
from Crypto.Cipher import DES
from time import time

key = b'\x01\x23\x45\x67\x89\xab\xcd\xef'   # clé arbitraire 
des = DES.new(key, DES.MODE_ECB)
plain = b'\x00'*8

n = 100000
t0 = time()
for i in range(n):
    _ = des.encrypt(plain)
t1 = time()
rate = n / (t1 - t0)
print(f"DES encryptions/sec ≈ {rate:.0f}")
