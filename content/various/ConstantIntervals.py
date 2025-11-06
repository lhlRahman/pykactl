"""
 * Author: Simon Lindholm
 * Date: 2015-03-20
 * License: CC0
 * Source: me
 * Description: Split a monotone function on [from, to) into a minimal set of half-open intervals on which it has the same value.
 *  Runs a callback g for each such interval.
 * Usage: constantIntervals(0, len(v), lambda x: v[x], lambda lo, hi, val: ...)
 * Time: O(k\log\frac{n}{k})
 * Status: tested
"""

def constantIntervals(from_, to, f, g):
    if to <= from_:
        return
    
    def rec(from_, to, i, p, q):
        if p == q:
            return i, p
        if from_ == to:
            g(i, to, p)
            return to, q
        else:
            mid = (from_ + to) >> 1
            i, p = rec(from_, mid, i, p, f(mid))
            i, p = rec(mid + 1, to, i, p, q)
            return i, p
    
    i = from_
    p = f(i)
    q = f(to - 1)
    i, p = rec(from_, to - 1, i, p, q)
    g(i, to, q)

