"""
 * Author: chilli, SJTU, pajenegod
 * Date: 2020-03-04
 * License: CC0
 * Source: own
 * Description: Pollard-rho randomized factorization algorithm. Returns prime
 * factors of a number, in arbitrary order (e.g. 2299 -> \{11, 19, 11\}).
 * Time: $O(n^{1/4})$, less for numbers with small factors.
 * Status: stress-tested
"""

from math import gcd
from ModMulLL import modmul
from MillerRabin import isPrime

def pollard(n):
    x = y = 0
    t = 30
    prd = 2
    i = 1
    
    while True:
        t += 1
        if t % 40 or gcd(prd, n) == 1:
            if x == y:
                i += 1
                x = i
                y = (modmul(x, x, n) + i) % n
            q = modmul(prd, max(x, y) - min(x, y), n)
            if q:
                prd = q
            x = (modmul(x, x, n) + i) % n
            y = (modmul(modmul(y, y, n) + i, modmul(y, y, n) + i, n) + i) % n
        else:
            break
    
    return gcd(prd, n)

def factor(n):
    if n == 1:
        return []
    if isPrime(n):
        return [n]
    x = pollard(n)
    l = factor(x)
    r = factor(n // x)
    l.extend(r)
    return l

