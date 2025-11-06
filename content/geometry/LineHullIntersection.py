"""
 * Author: Oleksandr Bacherikov, chilli
 * Date: 2019-05-07
 * License: Boost Software License
 * Source: https://github.com/AlCash07/ACTL/blob/master/include/actl/geometry/algorithm/intersect/line_convex_polygon.hpp
 * Description: Line-convex polygon intersection. The polygon must be ccw and have no collinear points.
 * lineHull(line, poly) returns a pair describing the intersection of a line with the polygon:
 *  \begin{itemize*}
 *    \item $(-1, -1)$ if no collision,
 *    \item $(i, -1)$ if touching the corner $i$,
 *    \item $(i, i)$ if along side $(i, i+1)$,
 *    \item $(i, j)$ if crossing sides $(i, i+1)$ and $(j, j+1)$.
 *  \end{itemize*}
 *  In the last case, if a corner $i$ is crossed, this is treated as happening on side $(i, i+1)$.
 *  The points are returned in the same order as the line hits the polygon.
 * \texttt{extrVertex} returns the point of a hull with the max projection onto a line.
 * Time: O(\log n)
 * Status: stress-tested
"""

from Point import sgn

def extrVertex(poly, dir):
    n = len(poly)
    
    def cmp(i, j):
        return sgn(dir.perp().cross(poly[i % n] - poly[j % n]))
    
    def extr(i):
        return cmp(i + 1, i) >= 0 and cmp(i, i - 1 + n) < 0
    
    lo = 0
    hi = n
    if extr(0):
        return 0
    while lo + 1 < hi:
        m = (lo + hi) // 2
        if extr(m):
            return m
        ls = cmp(lo + 1, lo)
        ms = cmp(m + 1, m)
        if ls < ms or (ls == ms and ls == cmp(lo, m)):
            hi = m
        else:
            lo = m
    return lo

def lineHull(a, b, poly):
    def cmpL(i):
        return sgn(a.cross(poly[i], b))
    
    endA = extrVertex(poly, (a - b).perp())
    endB = extrVertex(poly, (b - a).perp())
    if cmpL(endA) < 0 or cmpL(endB) > 0:
        return (-1, -1)
    
    res = [0, 0]
    for i in range(2):
        lo = endB
        hi = endA
        n = len(poly)
        while (lo + 1) % n != hi:
            m = ((lo + hi + (0 if lo < hi else n)) // 2) % n
            if cmpL(m) == cmpL(endB):
                lo = m
            else:
                hi = m
        res[i] = (lo + (not cmpL(hi))) % n
        endA, endB = endB, endA
    
    if res[0] == res[1]:
        return (res[0], -1)
    if not cmpL(res[0]) and not cmpL(res[1]):
        diff = (res[0] - res[1] + len(poly) + 1) % len(poly)
        if diff == 0:
            return (res[0], res[0])
        elif diff == 2:
            return (res[1], res[1])
    return tuple(res)

