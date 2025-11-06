"""
 * Author: Oleksandr Bacherikov, chilli
 * Date: 2019-05-05
 * License: Boost Software License
 * Source: https://codeforces.com/blog/entry/48868
 * Description: Returns the two points with max distance on a convex hull (ccw,
 * no duplicate/collinear points).
 * Status: stress-tested, tested on kattis:roberthood
 * Time: O(n)
"""

def hullDiameter(S):
    n = len(S)
    j = 0 if n < 2 else 1
    res = (0, (S[0], S[0]))
    for i in range(j):
        while True:
            res = max(res, ((S[i] - S[j]).dist2(), (S[i], S[j])))
            if (S[(j + 1) % n] - S[j]).cross(S[i + 1] - S[i]) >= 0:
                break
            j = (j + 1) % n
    return res[1]

