"""
 * Author: Simon Lindholm
 * Date: 2016-12-15
 * License: CC0
 * Source: http://en.wikipedia.org/wiki/Floyd–Warshall_algorithm
 * Description: Calculates all-pairs shortest path in a directed graph that might have negative edge weights.
 * Input is an distance matrix $m$, where $m[i][j] = \texttt{inf}$ if $i$ and $j$ are not adjacent.
 * As output, $m[i][j]$ is set to the shortest distance between $i$ and $j$, \texttt{inf} if no path,
 * or \texttt{-inf} if the path goes through a negative-weight cycle.
 * Time: O(N^3)
 * Status: slightly tested
"""

inf = 1 << 62

def floydWarshall(m):
    n = len(m)
    for i in range(n):
        m[i][i] = min(m[i][i], 0)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if m[i][k] != inf and m[k][j] != inf:
                    newDist = max(m[i][k] + m[k][j], -inf)
                    m[i][j] = min(m[i][j], newDist)
    for k in range(n):
        if m[k][k] < 0:
            for i in range(n):
                for j in range(n):
                    if m[i][k] != inf and m[k][j] != inf:
                        m[i][j] = -inf

