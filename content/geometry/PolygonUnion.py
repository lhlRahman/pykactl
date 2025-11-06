"""
 * Author: black_horse2014, chilli
 * Date: 2019-10-29
 * License: Unknown
 * Source: https://codeforces.com/gym/101673/submission/50481926
 * Description: Calculates the area of the union of $n$ polygons (not necessarily
 * convex). The points within each polygon must be given in CCW order.
 * (Epsilon checks may optionally be added to sideOf/sgn, but shouldn't be needed.)
 * Time: $O(N^2)$, where $N$ is the total number of points
 * Status: stress-tested, Submitted on ECNA 2017 Problem A
"""

from Point import sgn
from sideOf import sideOf

def rat(a, b):
    return a.x / b.x if sgn(b.x) else a.y / b.y

def polyUnion(poly):
    ret = 0
    for i in range(len(poly)):
        for v in range(len(poly[i])):
            A = poly[i][v]
            B = poly[i][(v + 1) % len(poly[i])]
            segs = [(0, 0), (1, 0)]
            for j in range(len(poly)):
                if i != j:
                    for u in range(len(poly[j])):
                        C = poly[j][u]
                        D = poly[j][(u + 1) % len(poly[j])]
                        sc = sideOf(A, B, C)
                        sd = sideOf(A, B, D)
                        if sc != sd:
                            sa = C.cross(D, A)
                            sb = C.cross(D, B)
                            if min(sc, sd) < 0:
                                segs.append((sa / (sa - sb), sgn(sc - sd)))
                        elif not sc and not sd and j < i and sgn((B - A).dot(D - C)) > 0:
                            segs.append((rat(C - A, B - A), 1))
                            segs.append((rat(D - A, B - A), -1))
            
            segs.sort()
            for s in segs:
                s = (min(max(s[0], 0.0), 1.0), s[1])
            
            sum_val = 0
            cnt = segs[0][1]
            for j in range(1, len(segs)):
                if not cnt:
                    sum_val += segs[j][0] - segs[j - 1][0]
                cnt += segs[j][1]
            
            ret += A.cross(B) * sum_val
    
    return ret / 2

