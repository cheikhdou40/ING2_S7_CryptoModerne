import ctypes
import datetime

libc = ctypes.CDLL("libc.so.6")

# Plage : du 1er Janvier 2025 au 18 Décembre 2025
start_time = int(datetime.datetime(2025, 1, 1, 0, 0, 0).timestamp())
end_time = int(datetime.datetime(2025, 12, 18, 23, 59, 59).timestamp())

print(f"Génération massive : {end_time - start_time} secondes à tester...")

with open("keys.txt", "w") as f:
    for seed in range(start_time, end_time):
        libc.srand(seed)
        key_hex = ""
        for _ in range(16):
            # Le code du prof fait rand() % 256
            byte = libc.rand() % 256
            key_hex += f"{byte:02x}"
        f.write(f"{seed}:{key_hex}\n")

print("Fichier keys.txt prêt.")
