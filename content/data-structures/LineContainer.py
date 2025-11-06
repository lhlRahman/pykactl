"""
 * Author: Simon Lindholm
 * Date: 2017-04-20
 * License: CC0
 * Source: own work
 * Description: Container where you can add lines of the form kx+m, and query maximum values at points x.
 *  Useful for dynamic programming (``convex hull trick'').
 * Time: O(\log N)
 * Status: stress-tested
"""

from sortedcontainers import SortedList

class Line:
    def __init__(self, k, m, p=0):
        self.k = k
        self.m = m
        self.p = p
    
    def __lt__(self, other):
        if isinstance(other, Line):
            return self.k < other.k
        return self.p < other

class LineContainer:
    def __init__(self):
        self.lines = SortedList(key=lambda x: x.k)
        self.inf = 10**18
    
    def div(self, a, b):  # floored division
        return a // b - (1 if (a ^ b) < 0 and a % b else 0)
    
    def isect(self, x, y):
        if y is None:
            x.p = self.inf
            return False
        if x.k == y.k:
            x.p = self.inf if x.m > y.m else -self.inf
        else:
            x.p = self.div(y.m - x.m, x.k - y.k)
        return x.p >= y.p
    
    def add(self, k, m):
        line = Line(k, m)
        idx = self.lines.bisect_left(line)
        self.lines.add(line)
        
        # Remove lines that are now irrelevant
        # Forward cleanup
        while idx + 1 < len(self.lines):
            if self.isect(self.lines[idx], self.lines[idx + 1] if idx + 1 < len(self.lines) else None):
                self.lines.pop(idx + 1)
            else:
                break
        
        # Backward cleanup
        if idx > 0:
            if self.isect(self.lines[idx - 1], self.lines[idx]):
                self.lines.pop(idx)
                idx -= 1
        
        while idx > 0:
            if self.isect(self.lines[idx - 1], self.lines[idx] if idx < len(self.lines) else None):
                if self.lines[idx - 1].p >= self.lines[idx].p:
                    self.lines.pop(idx)
                    idx -= 1
                else:
                    break
            else:
                break
    
    def query(self, x):
        assert self.lines
        idx = self.lines.bisect_left(Line(0, 0, x))
        if idx == len(self.lines):
            idx -= 1
        l = self.lines[idx]
        return l.k * x + l.m

