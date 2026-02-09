import random
import math
from math import gcd

# --------------------------
# Good PRNG: Python's random
# --------------------------
def estimate_pi_good(N):
    coprime_count = 0
    for _ in range(N):
        x = random.randint(1, 1000000)
        y = random.randint(1, 1000000)
        if gcd(x, y) == 1:
            coprime_count += 1
    p = coprime_count / N
    pi_est = math.sqrt(6 / p)
    return pi_est

# --------------------------
# Weak PRNG: Linear Congruential Generator (LCG)
# --------------------------
def LCG(seed, a=1664525, c=1013904223, m=2**32):
    while True:
        seed = (a * seed + c) % m
        yield seed

def estimate_pi_lcg(N, seed=12345):
    gen = LCG(seed)
    coprime_count = 0
    for _ in range(N):
        x = next(gen)
        y = next(gen)
        if gcd(x, y) == 1:
            coprime_count += 1
    p = coprime_count / N
    pi_est = math.sqrt(6 / p)
    return pi_est

# --------------------------
# Experiment
# --------------------------
N = 100000  # number of pairs (try 10^6 if you want higher precision)
pi_good = estimate_pi_good(N)
pi_lcg = estimate_pi_lcg(N)

print("Estimated π using GOOD PRNG :", pi_good)
print("Estimated π using WEAK LCG  :", pi_lcg)
