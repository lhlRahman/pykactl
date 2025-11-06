"""
 * Author: Lucian Bicsi, Simon Lindholm
 * Date: 2017-10-31
 * License: CC0
 * Description: Given $f$ and $N$, finds the smallest fraction $p/q \in [0, 1]$
 * such that $f(p/q)$ is true, and $p, q \le N$.
 * You may want to throw an exception from $f$ if it finds an exact solution,
 * in which case $N$ can be removed.
 * Usage: fracBS(lambda f: f.p>=3*f.q, 10)  # returns Frac(1,3)
 * Time: O(\log(N))
 * Status: stress-tested for n <= 300
"""

class Frac:
    def __init__(self, p, q):
        self.p = p
        self.q = q

def fracBS(f, N):
    dir = True
    A = B = True
    lo = Frac(0, 1)
    hi = Frac(1, 1)  # Set hi to Frac(1, 0) to search (0, N]
    
    if f(lo):
        return lo
    
    assert f(hi)
    
    while A or B:
        adv = 0
        step = 1  # move hi if dir, else lo
        si = 0
        
        while step:
            adv += step
            mid = Frac(lo.p * adv + hi.p, lo.q * adv + hi.q)
            
            if abs(mid.p) > N or mid.q > N or dir == (not f(mid)):
                adv -= step
                si = 2
            
            if si == 2:
                step //= 2
            else:
                step *= 2
        
        hi.p += lo.p * adv
        hi.q += lo.q * adv
        dir = not dir
        lo, hi = hi, lo
        A = B
        B = bool(adv)
    
    return hi if dir else lo

