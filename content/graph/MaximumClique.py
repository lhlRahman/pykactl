"""
 * Author: chilli, SJTU, Janez Konc
 * Date: 2019-05-10
 * License: GPL3+
 * Source: https://en.wikipedia.org/wiki/MaxCliqueDyn_maximum_clique_algorithm, https://gitlab.com/janezkonc/mcqd/blob/master/mcqd.h
 * Description: Quickly finds a maximum clique of a graph (given as symmetric bitset
 * matrix; self-edges not allowed). Can be used to find a maximum independent
 * set by finding a clique of the complement graph.
 * Time: Runs in about 1s for n=155 and worst case random graphs (p=.90). Runs
 * faster for sparse graphs.
 * Status: stress-tested
"""

class Vertex:
    def __init__(self, i):
        self.i = i
        self.d = 0

class Maxclique:
    def __init__(self, conn):
        self.limit = 0.025
        self.pk = 0
        self.e = conn
        self.V = [Vertex(i) for i in range(len(conn))]
        self.C = [[] for _ in range(len(self.e) + 1)]
        self.qmax = []
        self.q = []
        self.S = [0] * len(self.C)
        self.old = [0] * len(self.C)
    
    def init(self, r):
        for v in r:
            v.d = 0
        for v in r:
            for j in r:
                if self.e[v.i][j.i]:
                    v.d += 1
        r.sort(key=lambda v: -v.d)
        mxD = r[0].d
        for i in range(len(r)):
            r[i].d = min(i, mxD) + 1
    
    def expand(self, R, lev=1):
        self.S[lev] += self.S[lev - 1] - self.old[lev]
        self.old[lev] = self.S[lev - 1]
        
        while R:
            if len(self.q) + R[-1].d <= len(self.qmax):
                return
            self.q.append(R[-1].i)
            T = [Vertex(v.i) for v in R if self.e[R[-1].i][v.i]]
            
            if T:
                self.S[lev] += 1
                self.pk += 1
                if self.S[lev] / self.pk < self.limit:
                    self.init(T)
                
                j = 0
                mxk = 1
                mnk = max(len(self.qmax) - len(self.q) + 1, 1)
                self.C[1].clear()
                self.C[2].clear()
                
                for v in T:
                    k = 1
                    while any(self.e[v.i][i] for i in self.C[k]):
                        k += 1
                    if k > mxk:
                        mxk = k
                        if mxk + 1 < len(self.C):
                            self.C[mxk + 1].clear()
                    if k < mnk:
                        T[j].i = v.i
                        j += 1
                    self.C[k].append(v.i)
                
                if j > 0:
                    T[j - 1].d = 0
                
                for k in range(mnk, mxk + 1):
                    for i in self.C[k]:
                        T[j].i = i
                        T[j].d = k
                        j += 1
                
                self.expand(T[:j], lev + 1)
            elif len(self.q) > len(self.qmax):
                self.qmax = self.q[:]
            
            self.q.pop()
            R.pop()
    
    def maxClique(self):
        self.init(self.V)
        self.expand(self.V)
        return self.qmax

