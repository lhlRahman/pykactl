"""
 * Author: chilli, pajenegod
 * Date: 2020-02-20
 * License: CC0
 * Source: Folklore
 * Description: Data structure for computing lowest common ancestors in a tree
 * (with 0 as root). C should be an adjacency list of the tree, either directed
 * or undirected.
 * Time: $O(N \log N + Q)$
 * Status: stress-tested
"""

from RMQ import RMQ

class LCA:
    def __init__(self, C):
        self.T = 0
        self.time = [0] * len(C)
        self.path = []
        self.ret = []
        self.dfs(C, 0, -1)
        self.rmq = RMQ(self.ret)
    
    def dfs(self, C, v, par):
        self.time[v] = self.T
        self.T += 1
        for y in C[v]:
            if y != par:
                self.path.append(v)
                self.ret.append(self.time[v])
                self.dfs(C, y, v)
    
    def lca(self, a, b):
        if a == b:
            return a
        a, b = min(self.time[a], self.time[b]), max(self.time[a], self.time[b])
        return self.path[self.rmq.query(a, b)]
    
    # dist(a,b): return depth[a] + depth[b] - 2*depth[lca(a,b)]

