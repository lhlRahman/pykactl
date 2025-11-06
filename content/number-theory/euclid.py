"""
 * Author: Unknown
 * Date: 2002-09-15
 * Source: predates tinyKACTL
 * Description: Finds two integers $x$ and $y$, such that $ax+by=\gcd(a,b)$. If
 * you just need gcd, use the built in \texttt{\_\_gcd} instead.
 * If $a$ and $b$ are coprime, then $x$ is the inverse of $a \pmod{b}$.
"""

from math import gcd

def euclid(a, b):
    if not b:
        return a, 1, 0
    d, y, x = euclid(b, a % b)
    y -= a // b * x
    return d, x, y

