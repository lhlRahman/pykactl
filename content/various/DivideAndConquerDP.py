"""
 * Author: Simon Lindholm
 * License: CC0
 * Source: Codeforces
 * Description: Given $a[i] = \min_{lo(i) \le k < hi(i)}(f(i, k))$ where the (minimal)
 * optimal $k$ increases with $i$, computes $a[i]$ for $i = L..R-1$.
 * Time: O((N + (hi-lo)) \log N)
 * Status: tested on http://codeforces.com/contest/321/problem/E
"""

class DP:
    def __init__(self):
        self.res = {}
    
    def lo(self, ind):
        return 0
    
    def hi(self, ind):
        return ind
    
    def f(self, ind, k):
        # Define your cost function here
        return 0
    
    def store(self, ind, k, v):
        self.res[ind] = (k, v)
    
    def rec(self, L, R, LO, HI):
        if L >= R:
            return
        mid = (L + R) >> 1
        best = (float('inf'), LO)
        for k in range(max(LO, self.lo(mid)), min(HI, self.hi(mid))):
            best = min(best, (self.f(mid, k), k))
        self.store(mid, best[1], best[0])
        self.rec(L, mid, LO, best[1] + 1)
        self.rec(mid + 1, R, best[1], HI)
    
    def solve(self, L, R):
        self.rec(L, R, -10**9, 10**9)

