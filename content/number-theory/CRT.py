"""
 * Author: Simon Lindholm
 * Date: 2019-05-22
 * License: CC0
 * Description: Chinese Remainder Theorem.
 *
 * \texttt{crt(a, m, b, n)} computes $x$ such that $x\equiv a \pmod m$, $x\equiv b \pmod n$.
 * If $|a| < m$ and $|b| < n$, $x$ will obey $0 \le x < \text{lcm}(m, n)$.
 * Assumes $mn < 2^{62}$.
 * Time: $\log(n)$
 * Status: Works
"""

from euclid import euclid

def crt(a, m, b, n):
    if n > m:
        a, b = b, a
        m, n = n, m
    
    g, x, y = euclid(m, n)
    assert (a - b) % g == 0  # else no solution
    x = (b - a) % n * x % n // g * m + a
    return x if x >= 0 else x + m * n // g

