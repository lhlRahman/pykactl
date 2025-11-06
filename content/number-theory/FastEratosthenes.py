"""
 * Author: Jakob Kogler, chilli, pajenegod
 * Date: 2020-04-12
 * License: CC0
 * Description: Prime sieve for generating all primes smaller than LIM.
 * Time: LIM=1e9 $\approx$ 1.5s
 * Status: Stress-tested
 * Details: Despite its n log log n complexity, segmented sieve is still faster
 * than other options, including bitset sieves and linear sieves. This is
 * primarily due to its low memory usage, which reduces cache misses. This
 * implementation skips even numbers.
"""

from math import isqrt, log

LIM = 1000000
isPrime = [False] * LIM

def eratosthenes():
    global isPrime
    S = isqrt(LIM)
    R = LIM // 2
    pr = [2]
    sieve = [0] * (S + 1)
    pr_reserve = int(LIM / log(LIM) * 1.1)
    cp = []
    
    for i in range(3, S + 1, 2):
        if not sieve[i]:
            cp.append([i, i * i // 2])
            for j in range(i * i, S + 1, 2 * i):
                sieve[j] = 1
    
    for L in range(1, R + 1, S):
        block = [False] * S
        for p_idx in range(len(cp)):
            p, idx = cp[p_idx]
            i = idx
            while i < S + L:
                if i - L >= 0 and i - L < S:
                    block[i - L] = True
                i += p
            cp[p_idx][1] = i
        
        for i in range(min(S, R - L)):
            if not block[i]:
                pr.append((L + i) * 2 + 1)
    
    isPrime = [False] * LIM
    for i in pr:
        if i < LIM:
            isPrime[i] = True
    
    return pr

