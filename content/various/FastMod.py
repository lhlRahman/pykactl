"""
 * Author: Simon Lindholm
 * Date: 2020-05-30
 * License: CC0
 * Source: https://en.wikipedia.org/wiki/Barrett_reduction
 * Description: Compute $a \% b$ about 5 times faster than usual, where $b$ is constant but not known at compile time.
 * Returns a value congruent to $a \pmod b$ in the range $[0, 2b)$.
 * Status: proven correct, stress-tested
 * Details:
 * More precisely, it can be proven that the result equals 0 only if $a = 0$,
 * and otherwise lies in $[1, (1 + a/2^64) * b)$.
"""

class FastMod:
    def __init__(self, b):
        self.b = b
        self.m = ((1 << 64) - 1) // b
    
    def reduce(self, a):  # a % b + (0 or b)
        return a - ((self.m * a) >> 64) * self.b

