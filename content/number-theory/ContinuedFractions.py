"""
 * Author: Simon Lindholm
 * Date: 2018-07-15
 * License: CC0
 * Source: Wikipedia
 * Description: Given $N$ and a real number $x \ge 0$, finds the closest rational approximation $p/q$ with $p, q \le N$.
 * It will obey $|p/q - x| \le 1/qN$.
 *
 * For consecutive convergents, $p_{k+1}q_k - q_{k+1}p_k = (-1)^k$.
 * ($p_k/q_k$ alternates between $>x$ and $<x$.)
 * If $x$ is rational, $y$ eventually becomes $\infty$;
 * if $x$ is the root of a degree $2$ polynomial the $a$'s eventually become cyclic.
 * Time: O(\log N)
 * Status: stress-tested for n <= 300
"""

def approximate(x, N):
    LP = 0
    LQ = 1
    P = 1
    Q = 0
    inf = 10**18
    y = x
    
    while True:
        lim = min(inf if not P else (N - LP) // P, 
                  inf if not Q else (N - LQ) // Q)
        a = int(y)
        b = min(a, lim)
        NP = b * P + LP
        NQ = b * Q + LQ
        
        if a > b:
            # If b > a/2, we have a semi-convergent that gives us a
            # better approximation; if b = a/2, we *may* have one.
            # Return {P, Q} here for a more canonical approximation.
            if abs(x - NP / NQ) < abs(x - P / Q):
                return (NP, NQ)
            else:
                return (P, Q)
        
        y = 1 / (y - a)
        if abs(y) > 3 * N:
            return (NP, NQ)
        
        LP = P
        P = NP
        LQ = Q
        Q = NQ

