"""
 * Author: Johan Sannemo
 * License: CC0
 * Description: Compute indices of smallest set of intervals covering another interval.
 * Intervals should be [inclusive, exclusive). To support [inclusive, inclusive],
 * change (A) to add or not R. Returns empty set on failure (or if G is empty).
 * Time: O(N \log N)
 * Status: Tested on kattis:intervalcover
"""

def cover(G, I):
    S = list(range(len(I)))
    S.sort(key=lambda x: I[x])
    R = []
    cur = G[0]
    at = 0
    while cur < G[1]:  # (A)
        mx = (cur, -1)
        while at < len(I) and I[S[at]][0] <= cur:
            mx = max(mx, (I[S[at]][1], S[at]))
            at += 1
        if mx[1] == -1:
            return []
        cur = mx[0]
        R.append(mx[1])
    return R

