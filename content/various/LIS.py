"""
 * Author: Johan Sannemo
 * License: CC0
 * Description: Compute indices for the longest increasing subsequence.
 * Time: $O(N \log N)$
 * Status: Tested on kattis:longincsubseq, stress-tested
"""

from bisect import bisect_left

def lis(S):
    if not S:
        return []
    prev = [0] * len(S)
    res = []
    for i in range(len(S)):
        # change bisect_left to bisect_right for longest non-decreasing subsequence
        idx = bisect_left(res, (S[i], 0))
        if idx == len(res):
            res.append((S[i], i))
        else:
            res[idx] = (S[i], i)
        prev[i] = 0 if idx == 0 else res[idx - 1][1]
    L = len(res)
    cur = res[-1][1]
    ans = [0] * L
    while L:
        L -= 1
        ans[L] = cur
        cur = prev[cur]
    return ans

