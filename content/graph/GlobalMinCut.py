"""
 * Author: Simon Lindholm
 * Date: 2021-01-09
 * License: CC0
 * Source: https://en.wikipedia.org/wiki/Stoer%E2%80%93Wagner_algorithm
 * Description: Find a global minimum cut in an undirected graph, as represented by an adjacency matrix.
 * Time: O(V^3)
 * Status: Stress-tested together with GomoryHu
"""

def globalMinCut(mat):
    best = (10**9, [])
    n = len(mat)
    co = [[i] for i in range(n)]
    
    for ph in range(1, n):
        w = mat[0][:]
        s = t = 0
        
        for it in range(n - ph):  # O(V^2) -> O(E log V) with prio. queue
            w[t] = -(10**9)
            s = t
            t = w.index(max(w))
            for i in range(n):
                w[i] += mat[t][i]
        
        best = min(best, (w[t] - mat[t][t], co[t]))
        co[s].extend(co[t])
        
        for i in range(n):
            mat[s][i] += mat[t][i]
        for i in range(n):
            mat[i][s] = mat[s][i]
        
        mat[0][t] = -(10**9)
    
    return best

