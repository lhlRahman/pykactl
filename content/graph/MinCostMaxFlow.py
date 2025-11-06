"""
 * Author: Stanford
 * Date: Unknown
 * Source: Stanford Notebook
 * Description: Min-cost max-flow.
 *  If costs can be negative, call setpi before maxflow, but note that negative cost cycles are not supported.
 *  To obtain the actual flow, look at positive values only.
 * Status: Tested on kattis:mincostmaxflow, stress-tested against another implementation
 * Time: $O(F E \log(V))$ where F is max flow. $O(VE)$ for setpi.
"""

import heapq

INF = 10**18

class Edge:
    def __init__(self, from_, to, rev, cap, cost, flow):
        self.from_ = from_
        self.to = to
        self.rev = rev
        self.cap = cap
        self.cost = cost
        self.flow = flow

class MCMF:
    def __init__(self, N):
        self.N = N
        self.ed = [[] for _ in range(N)]
        self.seen = [0] * N
        self.dist = [INF] * N
        self.pi = [0] * N
        self.par = [None] * N
    
    def addEdge(self, from_, to, cap, cost):
        if from_ == to:
            return
        self.ed[from_].append(Edge(from_, to, len(self.ed[to]), cap, cost, 0))
        self.ed[to].append(Edge(to, from_, len(self.ed[from_]) - 1, 0, -cost, 0))
    
    def path(self, s):
        self.seen = [0] * self.N
        self.dist = [INF] * self.N
        self.dist[s] = 0
        
        q = [(0, s)]
        
        while q:
            _, s = heapq.heappop(q)
            if self.seen[s]:
                continue
            self.seen[s] = 1
            di = self.dist[s] + self.pi[s]
            
            for e in self.ed[s]:
                if not self.seen[e.to]:
                    val = di - self.pi[e.to] + e.cost
                    if e.cap - e.flow > 0 and val < self.dist[e.to]:
                        self.dist[e.to] = val
                        self.par[e.to] = e
                        heapq.heappush(q, (self.dist[e.to], e.to))
        
        for i in range(self.N):
            self.pi[i] = min(self.pi[i] + self.dist[i], INF)
    
    def maxflow(self, s, t):
        totflow = 0
        totcost = 0
        
        while True:
            self.path(s)
            if not self.seen[t]:
                break
            
            fl = INF
            x = self.par[t]
            while x:
                fl = min(fl, x.cap - x.flow)
                x = self.par[x.from_]
            
            totflow += fl
            x = self.par[t]
            while x:
                x.flow += fl
                self.ed[x.to][x.rev].flow -= fl
                x = self.par[x.from_]
        
        for i in range(self.N):
            for e in self.ed[i]:
                totcost += e.cost * e.flow
        
        return (totflow, totcost // 2)
    
    # If some costs can be negative, call this before maxflow:
    def setpi(self, s):  # (otherwise, leave this out)
        self.pi = [INF] * self.N
        self.pi[s] = 0
        it = self.N
        ch = 1
        
        while ch and it:
            ch = 0
            it -= 1
            for i in range(self.N):
                if self.pi[i] != INF:
                    for e in self.ed[i]:
                        if e.cap:
                            v = self.pi[i] + e.cost
                            if v < self.pi[e.to]:
                                self.pi[e.to] = v
                                ch = 1
        
        assert it >= 0  # negative cost cycle

