"""
 * Author: Simon Lindholm
 * Date: 2015-03-15
 * License: CC0
 * Source: own work
 * Description: Self-explanatory methods for string hashing.
 * Status: stress-tested
"""

# Arithmetic mod 2^64-1. 2x slower than mod 2^64 and more
# code, but works on evil test data (e.g. Thue-Morse, where
# ABBA... and BAAB... of length 2^10 hash the same mod 2^64).
# Use simple integers if you think test data is random,
# or work mod 10^9+7 if the Birthday paradox is not a problem.

MOD = (1 << 64) - 1

class H:
    def __init__(self, x=0):
        self.x = x & MOD
    
    def __add__(self, o):
        r = self.x + o.x
        return H(r + (r < self.x))
    
    def __sub__(self, o):
        return self + H(~o.x & MOD)
    
    def __mul__(self, o):
        m = self.x * o.x
        lo = m & MOD
        hi = m >> 64
        return H(lo + hi)
    
    def get(self):
        return self.x + (self.x == MOD)
    
    def __eq__(self, o):
        return self.get() == o.get()
    
    def __lt__(self, o):
        return self.get() < o.get()
    
    def __hash__(self):
        return hash(self.get())

C = H(10**11 + 3)  # (order ~ 3e9; random also ok)

class HashInterval:
    def __init__(self, s):
        self.ha = [H()]
        self.pw = [H(1)]
        for c in s:
            self.ha.append(self.ha[-1] * C + H(ord(c)))
            self.pw.append(self.pw[-1] * C)
    
    def hashInterval(self, a, b):  # hash [a, b)
        return self.ha[b] - self.ha[a] * self.pw[b - a]

def getHashes(s, length):
    if len(s) < length:
        return []
    h = H()
    pw = H(1)
    for i in range(length):
        h = h * C + H(ord(s[i]))
        pw = pw * C
    ret = [h]
    for i in range(length, len(s)):
        h = h * C + H(ord(s[i])) - pw * H(ord(s[i - length]))
        ret.append(h)
    return ret

def hashString(s):
    h = H()
    for c in s:
        h = h * C + H(ord(c))
    return h

