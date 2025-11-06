"""
 * Author: chilli
 * Date: 2019-05-17
 * License: CC0
 * Source: https://github.com/ngthanhtrung23/ACM_Notebook_new
 * Description: Determine whether a point t lies inside a convex hull (CCW
 * order, with no collinear points). Returns true if point lies within
 * the hull. If strict is true, points on the boundary aren't included.
 * Usage:
 * Status: stress-tested
 * Time: O(\log N)
"""

from Point import sgn
from sideOf import sideOf
from OnSegment import onSegment

def inHull(l, p, strict=True):
    a = 1
    b = len(l) - 1
    r = not strict
    if len(l) < 3:
        return r and onSegment(l[0], l[-1], p)
    if sideOf(l[0], l[a], l[b]) > 0:
        a, b = b, a
    if sideOf(l[0], l[a], p) >= r or sideOf(l[0], l[b], p) <= -r:
        return False
    while abs(a - b) > 1:
        c = (a + b) // 2
        if sideOf(l[0], l[c], p) > 0:
            b = c
        else:
            a = c
    return sgn(l[a].cross(l[b], p)) < r

