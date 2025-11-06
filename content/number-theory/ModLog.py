"""
 * Author: Bjorn Martinsson
 * Date: 2020-06-03
 * License: CC0
 * Source: own work
 * Description: Returns the smallest $x > 0$ s.t. $a^x = b \pmod m$, or
 * $-1$ if no such $x$ exists. modLog(a,1,m) can be used to
 * calculate the order of $a$.
 * Time: $O(\sqrt m)$
 * Status: tested for all 0 <= a,x < 500 and 0 < m < 500.
"""

from math import gcd, isqrt

def modLog(a, b, m):
    n = isqrt(m) + 1
    e = f = 1
    j = 1
    A = {}
    
    while j <= n and (e := f := e * a % m) != b % m:
        A[e * b % m] = j
        j += 1
    
    if e == b % m:
        return j
    
    if gcd(m, e) == gcd(m, b):
        for i in range(2, n + 2):
            e = e * f % m
            if e in A:
                return n * i - A[e]
    
    return -1

