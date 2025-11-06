"""
 * Author: Simon Lindholm
 * Date: 2020-10-12
 * License: CC0
 * Source: https://en.wikipedia.org/wiki/Misra_%26_Gries_edge_coloring_algorithm
 * https://codeforces.com/blog/entry/75431 for the note about bipartite graphs.
 * Description: Given a simple, undirected graph with max degree $D$, computes a
 * $(D + 1)$-coloring of the edges such that no neighboring edges share a color.
 * ($D$-coloring is NP-hard, but can be done for bipartite graphs by repeated matchings of
 * max-degree nodes.)
 * Time: O(NM)
 * Status: stress-tested, tested on kattis:gamescheduling
"""

def edgeColoring(N, eds):
    cc = [0] * (N + 1)
    ret = [0] * len(eds)
    fan = [0] * N
    free = [0] * N
    loc = []
    
    for e in eds:
        cc[e[0]] += 1
        cc[e[1]] += 1
    
    ncols = max(cc) + 1
    adj = [[-1] * ncols for _ in range(N)]
    
    for i, e in enumerate(eds):
        u, v = e
        fan[0] = v
        loc = [0] * ncols
        at = u
        end = u
        c = free[u]
        ind = 0
        
        d = free[v]
        v_temp = v
        while not loc[d] and (v_temp := adj[u][d]) != -1:
            ind += 1
            loc[d] = ind
            cc[ind] = d
            fan[ind] = v_temp
            d = free[v_temp]
        
        cc[loc[d]] = c
        
        cd = d
        at_temp = at
        while at_temp != -1:
            next_at = adj[at_temp][cd]
            adj[at_temp][cd], adj[end][cd ^ c ^ d] = adj[end][cd ^ c ^ d], adj[at_temp][cd]
            end = at_temp
            at_temp = next_at
            cd ^= c ^ d
        
        i = 0
        while adj[fan[i]][d] != -1:
            left = fan[i]
            i += 1
            right = fan[i]
            e_val = cc[i]
            adj[u][e_val] = left
            adj[left][e_val] = u
            adj[right][e_val] = -1
            free[right] = e_val
        
        adj[u][d] = fan[i]
        adj[fan[i]][d] = u
        
        for y in [fan[0], u, end]:
            z = 0
            while adj[y][z] != -1:
                z += 1
            free[y] = z
    
    for i in range(len(eds)):
        u, v = eds[i]
        ret_val = 0
        while adj[u][ret_val] != v:
            ret_val += 1
        ret[i] = ret_val
    
    return ret

