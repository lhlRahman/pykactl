"""
 * Author: David Rydh, Per Austrin
 * Date: 2003-03-16
 * Description: Basic polynomial operations.
"""

class Poly:
    def __init__(self, a):
        self.a = a
    
    def __call__(self, x):
        val = 0.0
        for i in range(len(self.a) - 1, -1, -1):
            val = val * x + self.a[i]
        return val
    
    def diff(self):
        for i in range(1, len(self.a)):
            self.a[i - 1] = i * self.a[i]
        self.a.pop()
    
    def divroot(self, x0):
        b = self.a[-1]
        self.a[-1] = 0
        for i in range(len(self.a) - 2, -1, -1):
            c = self.a[i]
            self.a[i] = self.a[i + 1] * x0 + b
            b = c
        self.a.pop()

