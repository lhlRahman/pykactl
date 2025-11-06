"""
 * Author: Lucian Bicsi
 * Date: 2017-10-31
 * License: CC0
 * Source: Wikipedia
 * Description: Recovers any $n$-order linear recurrence relation from the first
 * $2n$ terms of the recurrence.
 * Useful for guessing linear recurrences after brute-forcing the first terms.
 * Should work on any field, but numerical stability for floats is not guaranteed.
 * Output will have size $\le n$.
 * Usage: berlekampMassey([0, 1, 1, 3, 5, 11])  # returns [1, 2]
 * Time: O(N^2)
 * Status: bruteforce-tested mod 5 for n <= 5 and all s
"""

mod = 1000000007

def modpow(b, e, m=mod):
    res = 1
    while e:
        if e & 1:
            res = res * b % m
        b = b * b % m
        e //= 2
    return res

def berlekampMassey(s):
    n = len(s)
    L = m = 0
    C = [0] * n
    B = [0] * n
    C[0] = B[0] = 1
    b = 1
    
    for i in range(n):
        m += 1
        d = s[i] % mod
        for j in range(1, L + 1):
            d = (d + C[j] * s[i - j]) % mod
        if d == 0:
            continue
        T = C[:]
        coef = d * modpow(b, mod - 2) % mod
        for j in range(m, n):
            C[j] = (C[j] - coef * B[j - m]) % mod
        if 2 * L <= i:
            L = i + 1 - L
            B = T
            b = d
            m = 0
    
    C = C[:L + 1]
    C = C[1:]
    for i in range(len(C)):
        C[i] = (mod - C[i]) % mod
    return C

