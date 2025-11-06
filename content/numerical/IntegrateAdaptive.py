"""
 * Author: Simon Lindholm
 * Date: 2015-02-11
 * License: CC0
 * Source: Wikipedia
 * Description: Fast integration using an adaptive Simpson's rule.
 * Usage:
	sphereVolume = quad(-1, 1, lambda x:
		quad(-1, 1, lambda y:
			quad(-1, 1, lambda z:
				x*x + y*y + z*z < 1)))
 * Status: mostly untested
"""

def S(f, a, b):
    return (f(a) + 4 * f((a + b) / 2) + f(b)) * (b - a) / 6

def rec(f, a, b, eps, S_val):
    c = (a + b) / 2
    S1 = S(f, a, c)
    S2 = S(f, c, b)
    T = S1 + S2
    if abs(T - S_val) <= 15 * eps or b - a < 1e-10:
        return T + (T - S_val) / 15
    return rec(f, a, c, eps / 2, S1) + rec(f, c, b, eps / 2, S2)

def quad(a, b, f, eps=1e-8):
    return rec(f, a, b, eps, S(f, a, b))

