"""
 * Author: Simon Lindholm
 * Date: 2016-10-08
 * License: CC0
 * Source: me
 * Description: Segment tree with ability to add or set values of large intervals, and compute max of intervals.
 * Can be changed to other things.
 * Use with a bump allocator for better performance, and SmallPtr or implicit indices to save memory.
 * Time: O(\log N).
 * Usage: tr = Node(v, 0, len(v))
 * Status: stress-tested a bit
"""

inf = 10**9

class Node:
    def __init__(self, *args):
        self.l = self.r = None
        self.mset = inf
        self.madd = 0
        self.val = -inf
        
        if len(args) == 2:
            # Large interval of -inf
            self.lo, self.hi = args
        else:
            # Initialize from list
            v, lo, hi = args
            self.lo, self.hi = lo, hi
            if lo + 1 < hi:
                mid = lo + (hi - lo) // 2
                self.l = Node(v, lo, mid)
                self.r = Node(v, mid, hi)
                self.val = max(self.l.val, self.r.val)
            else:
                self.val = v[lo]
    
    def query(self, L, R):
        if R <= self.lo or self.hi <= L:
            return -inf
        if L <= self.lo and self.hi <= R:
            return self.val
        self.push()
        return max(self.l.query(L, R), self.r.query(L, R))
    
    def set(self, L, R, x):
        if R <= self.lo or self.hi <= L:
            return
        if L <= self.lo and self.hi <= R:
            self.mset = self.val = x
            self.madd = 0
        else:
            self.push()
            self.l.set(L, R, x)
            self.r.set(L, R, x)
            self.val = max(self.l.val, self.r.val)
    
    def add(self, L, R, x):
        if R <= self.lo or self.hi <= L:
            return
        if L <= self.lo and self.hi <= R:
            if self.mset != inf:
                self.mset += x
            else:
                self.madd += x
            self.val += x
        else:
            self.push()
            self.l.add(L, R, x)
            self.r.add(L, R, x)
            self.val = max(self.l.val, self.r.val)
    
    def push(self):
        if not self.l:
            mid = self.lo + (self.hi - self.lo) // 2
            self.l = Node(self.lo, mid)
            self.r = Node(mid, self.hi)
        if self.mset != inf:
            self.l.set(self.lo, self.hi, self.mset)
            self.r.set(self.lo, self.hi, self.mset)
            self.mset = inf
        elif self.madd:
            self.l.add(self.lo, self.hi, self.madd)
            self.r.add(self.lo, self.hi, self.madd)
            self.madd = 0

