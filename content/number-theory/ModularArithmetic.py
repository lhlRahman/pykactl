"""
 * Author: Lukas Polacek
 * Date: 2009-09-28
 * License: CC0
 * Source: folklore
 * Description: Operators for modular arithmetic. You need to set {\tt mod} to
 * some number first and then you can use the structure.
"""

from euclid import euclid

mod = 17  # change to something else

class Mod:
    def __init__(self, xx):
        self.x = xx
    
    def __add__(self, b):
        return Mod((self.x + b.x) % mod)
    
    def __sub__(self, b):
        return Mod((self.x - b.x + mod) % mod)
    
    def __mul__(self, b):
        return Mod((self.x * b.x) % mod)
    
    def __truediv__(self, b):
        return self * self.invert(b)
    
    def invert(self, a):
        g, x, y = euclid(a.x, mod)
        assert g == 1
        return Mod((x + mod) % mod)
    
    def __pow__(self, e):
        if not e:
            return Mod(1)
        r = self ** (e // 2)
        r = r * r
        return self * r if e & 1 else r

