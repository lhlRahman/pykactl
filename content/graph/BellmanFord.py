"""
 * Author: Simon Lindholm
 * Date: 2015-02-23
 * License: CC0
 * Source: http://en.wikipedia.org/wiki/Bellman-Ford_algorithm
 * Description: Calculates shortest paths from $s$ in a graph that might have negative edge weights.
 * Unreachable nodes get dist = inf; nodes reachable through negative-weight cycles get dist = -inf.
 * Assumes $V^2 \max |w_i| < \tilde{} 2^{63}$.
 * Time: O(VE)
 * Status: Tested on kattis:shortestpath3
"""

inf = 10**18

class Ed:
    def __init__(self, a, b, w):
        self.a = a
        self.b = b
        self.w = w
    
    def s(self):
        return self.a if self.a < self.b else -self.a

class Node:
    def __init__(self):
        self.dist = inf
        self.prev = -1

def bellmanFord(nodes, eds, s):
    nodes[s].dist = 0
    eds.sort(key=lambda ed: ed.s())
    
    lim = len(nodes) // 2 + 2  # /3+100 with shuffled vertices
    for i in range(lim):
        for ed in eds:
            cur = nodes[ed.a]
            dest = nodes[ed.b]
            if abs(cur.dist) == inf:
                continue
            d = cur.dist + ed.w
            if d < dest.dist:
                dest.prev = ed.a
                dest.dist = d if i < lim - 1 else -inf
    
    for i in range(lim):
        for e in eds:
            if nodes[e.a].dist == -inf:
                nodes[e.b].dist = -inf

