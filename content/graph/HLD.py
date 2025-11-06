"""
 * Author: Benjamin Qi, Oleksandr Kulkov, chilli
 * Date: 2020-01-12
 * License: CC0
 * Source: https://codeforces.com/blog/entry/53170, https://github.com/bqi343/USACO/blob/master/Implementations/content/graphs%20(12)/Trees%20(10)/HLD%20(10.3).h
 * Description: Decomposes a tree into vertex disjoint heavy paths and light
 * edges such that the path from any leaf to the root contains at most log(n)
 * light edges. Code does additive modifications and max queries, but can
 * support commutative segtree modifications/queries on paths and subtrees.
 * Takes as input the full adjacency list. VALS\_EDGES being true means that
 * values are stored in the edges, as opposed to the nodes. All values
 * initialized to the segtree default. Root must be 0.
 * Time: O((\log N)^2)
 * Status: stress-tested against old HLD
"""

from LazySegmentTree import Node

class HLD:
    def __init__(self, adj, VALS_EDGES=False):
        self.N = len(adj)
        self.VALS_EDGES = VALS_EDGES
        self.tim = 0
        self.adj = [row[:] for row in adj]
        self.par = [-1] * self.N
        self.siz = [1] * self.N
        self.rt = [0] * self.N
        self.pos = [0] * self.N
        self.tree = Node(0, self.N)
        self.dfsSz(0)
        self.dfsHld(0)
    
    def dfsSz(self, v):
        for i, u in enumerate(self.adj[v]):
            if u in self.adj[v]:
                try:
                    self.adj[u].remove(v)
                except ValueError:
                    pass
            self.par[u] = v
            self.dfsSz(u)
            self.siz[v] += self.siz[u]
            if self.siz[u] > self.siz[self.adj[v][0]]:
                self.adj[v][i], self.adj[v][0] = self.adj[v][0], self.adj[v][i]
    
    def dfsHld(self, v):
        self.pos[v] = self.tim
        self.tim += 1
        for u in self.adj[v]:
            self.rt[u] = self.rt[v] if u == self.adj[v][0] else u
            self.dfsHld(u)
    
    def process(self, u, v, op):
        while True:
            if self.pos[u] > self.pos[v]:
                u, v = v, u
            if self.rt[u] == self.rt[v]:
                break
            op(self.pos[self.rt[v]], self.pos[v] + 1)
            v = self.par[self.rt[v]]
        op(self.pos[u] + self.VALS_EDGES, self.pos[v] + 1)
    
    def modifyPath(self, u, v, val):
        self.process(u, v, lambda l, r: self.tree.add(l, r, val))
    
    def queryPath(self, u, v):  # Modify depending on problem
        res = -10**9
        def update_res(l, r):
            nonlocal res
            res = max(res, self.tree.query(l, r))
        self.process(u, v, update_res)
        return res
    
    def querySubtree(self, v):  # modifySubtree is similar
        return self.tree.query(self.pos[v] + self.VALS_EDGES, self.pos[v] + self.siz[v])

