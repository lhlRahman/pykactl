"""
 * Author: chilli
 * Date: 2019-04-26
 * License: CC0
 * Source: https://cp-algorithms.com/graph/dinic.html
 * Description: Flow algorithm with complexity $O(VE\log U)$ where $U = \max |\text{cap}|$.
 * $O(\min(E^{1/2}, V^{2/3})E)$ if $U = 1$; $O(\sqrt{V}E)$ for bipartite matching.
 * Status: Tested on SPOJ FASTFLOW and SPOJ MATCHING, stress-tested
"""

class Edge:
    def __init__(self, to, rev, c, oc):
        self.to = to
        self.rev = rev
        self.c = c
        self.oc = oc
    
    def flow(self):  # if you need flows
        return max(self.oc - self.c, 0)

class Dinic:
    def __init__(self, n):
        self.lvl = [0] * n
        self.ptr = [0] * n
        self.q = [0] * n
        self.adj = [[] for _ in range(n)]
    
    def addEdge(self, a, b, c, rcap=0):
        self.adj[a].append(Edge(b, len(self.adj[b]), c, c))
        self.adj[b].append(Edge(a, len(self.adj[a]) - 1, rcap, rcap))
    
    def dfs(self, v, t, f):
        if v == t or not f:
            return f
        while self.ptr[v] < len(self.adj[v]):
            e = self.adj[v][self.ptr[v]]
            if self.lvl[e.to] == self.lvl[v] + 1:
                p = self.dfs(e.to, t, min(f, e.c))
                if p:
                    e.c -= p
                    self.adj[e.to][e.rev].c += p
                    return p
            self.ptr[v] += 1
        return 0
    
    def calc(self, s, t):
        flow = 0
        self.q[0] = s
        for L in range(31):  # 'int L=30' maybe faster for random data
            while True:
                self.lvl = [0] * len(self.q)
                self.ptr = [0] * len(self.q)
                qi = 0
                qe = 1
                self.lvl[s] = 1
                
                while qi < qe and not self.lvl[t]:
                    v = self.q[qi]
                    qi += 1
                    for e in self.adj[v]:
                        if not self.lvl[e.to] and e.c >> (30 - L):
                            self.q[qe] = e.to
                            qe += 1
                            self.lvl[e.to] = self.lvl[v] + 1
                
                while True:
                    p = self.dfs(s, t, 10**18)
                    if not p:
                        break
                    flow += p
                
                if not self.lvl[t]:
                    break
        
        return flow
    
    def leftOfMinCut(self, a):
        return self.lvl[a] != 0

