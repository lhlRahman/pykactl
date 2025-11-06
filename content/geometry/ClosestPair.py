"""
 * Author: Simon Lindholm
 * Date: 2019-04-17
 * License: CC0
 * Source: https://codeforces.com/blog/entry/58747
 * Description: Finds the closest pair of points.
 * Time: O(n \log n)
 * Status: stress-tested
"""

from math import sqrt
from sortedcontainers import SortedSet

def closest(v):
    assert len(v) > 1
    S = SortedSet()
    v = sorted(v, key=lambda p: p.y)
    ret = (10**18, (v[0], v[0]))
    j = 0
    for p in v:
        d_x = 1 + int(sqrt(ret[0]))
        d = type(p)(d_x, 0)
        while v[j].y <= p.y - d.x:
            S.remove(v[j])
            j += 1
        lo = S.bisect_left(p - d)
        hi = S.bisect_right(p + d)
        for i in range(lo, hi):
            pt = S[i]
            ret = min(ret, ((pt - p).dist2(), (pt, p)))
        S.add(p)
    return ret[1]

