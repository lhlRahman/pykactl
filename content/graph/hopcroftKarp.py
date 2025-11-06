"""
 * Author: Chen Xing
 * Date: 2009-10-13
 * License: CC0
 * Source: N/A
 * Description: Fast bipartite matching algorithm. Graph $g$ should be a list
 * of neighbors of the left partition, and $btoa$ should be a vector full of
 * -1's of the same size as the right partition. Returns the size of
 * the matching. $btoa[i]$ will be the match for vertex $i$ on the right side,
 * or $-1$ if it's not matched.
 * Usage: btoa = [-1] * m; hopcroftKarp(g, btoa)
 * Time: O(\sqrt{V}E)
 * Status: stress-tested by MinimumVertexCover, and tested on oldkattis.adkbipmatch and SPOJ:MATCHING
"""

def dfs(a, L, g, btoa, A, B):
    if A[a] != L:
        return False
    A[a] = -1
    for b in g[a]:
        if B[b] == L + 1:
            B[b] = 0
            if btoa[b] == -1 or dfs(btoa[b], L + 1, g, btoa, A, B):
                btoa[b] = a
                return True
    return False

def hopcroftKarp(g, btoa):
    res = 0
    A = [0] * len(g)
    B = [0] * len(btoa)
    cur = []
    next = []
    
    while True:
        A = [0] * len(g)
        B = [0] * len(btoa)
        # Find the starting nodes for BFS (i.e. layer 0).
        cur = []
        for a in btoa:
            if a != -1:
                A[a] = -1
        for a in range(len(g)):
            if A[a] == 0:
                cur.append(a)
        
        # Find all layers using bfs.
        lay = 1
        while True:
            islast = False
            next = []
            for a in cur:
                for b in g[a]:
                    if btoa[b] == -1:
                        B[b] = lay
                        islast = True
                    elif btoa[b] != a and not B[b]:
                        B[b] = lay
                        next.append(btoa[b])
            if islast:
                break
            if not next:
                return res
            for a in next:
                A[a] = lay
            cur, next = next, cur
            lay += 1
        
        # Use DFS to scan for augmenting paths.
        for a in range(len(g)):
            if dfs(a, 0, g, btoa, A, B):
                res += 1

