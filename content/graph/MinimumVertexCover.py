"""
 * Author: Johan Sannemo, Simon Lindholm
 * Date: 2016-12-15
 * License: CC0
 * Description: Finds a minimum vertex cover in a bipartite graph.
 *  The size is the same as the size of a maximum matching, and
 *  the complement is a maximum independent set.
 * Status: stress-tested
"""

from DFSMatching import dfsMatching

def cover(g, n, m):
    match = [-1] * m
    res = dfsMatching(g, match)
    lfound = [True] * n
    seen = [False] * m
    
    for it in match:
        if it != -1:
            lfound[it] = False
    
    q = []
    for i in range(n):
        if lfound[i]:
            q.append(i)
    
    while q:
        i = q.pop()
        lfound[i] = True
        for e in g[i]:
            if not seen[e] and match[e] != -1:
                seen[e] = True
                q.append(match[e])
    
    cover_set = []
    for i in range(n):
        if not lfound[i]:
            cover_set.append(i)
    for i in range(m):
        if seen[i]:
            cover_set.append(n + i)
    
    assert len(cover_set) == res
    return cover_set

