"""
 * Author: chilli, Takanori MAEHARA
 * Date: 2019-10-31
 * License: CC0
 * Source: https://github.com/spaghetti-source/algorithm/blob/master/geometry/_geom.cc#L744
 * Description: Returns the area of the intersection of a circle with a
 * ccw polygon.
 * Time: O(n)
 * Status: Tested on GNYR 2019 Gerrymandering, stress-tested
"""

from math import atan2, sqrt

def arg(p, q):
    return atan2(p.cross(q), p.dot(q))

def circlePoly(c, r, ps):
    def tri(p, q):
        r2 = r * r / 2
        d = q - p
        a = d.dot(p) / d.dist2()
        b = (p.dist2() - r * r) / d.dist2()
        det = a * a - b
        if det <= 0:
            return arg(p, q) * r2
        s = max(0.0, -a - sqrt(det))
        t = min(1.0, -a + sqrt(det))
        if t < 0 or 1 <= s:
            return arg(p, q) * r2
        u = p + d * s
        v = q + d * (t - 1)
        return arg(p, u) * r2 + u.cross(v) / 2 + arg(v, q) * r2
    
    sum = 0.0
    for i in range(len(ps)):
        sum += tri(ps[i] - c, ps[(i + 1) % len(ps)] - c)
    return sum

