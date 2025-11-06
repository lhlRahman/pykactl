"""
 * Author: chilli, Takanori MAEHARA, Benq, Simon Lindholm
 * Date: 2019-05-10
 * License: CC0
 * Source: https://github.com/spaghetti-source/algorithm/blob/master/graph/arborescence.cc
 * and https://github.com/bqi343/USACO/blob/42d177dfb9d6ce350389583cfa71484eb8ae614c/Implementations/content/graphs%20(12)/Advanced/DirectedMST.h for the reconstruction
 * Description: Finds a minimum spanning
 * tree/arborescence of a directed graph, given a root node. If no MST exists, returns -1.
 * Time: O(E \log V)
 * Status: Stress-tested, also tested on NWERC 2018 fastestspeedrun
"""

from collections import deque
from UnionFindRollback import RollbackUF

class Edge:
    def __init__(self, a, b, w):
        self.a = a
        self.b = b
        self.w = w

class Node:  # lazy skew heap node
    def __init__(self, key):
        self.key = key
        self.l = None
        self.r = None
        self.delta = 0
    
    def prop(self):
        self.key.w += self.delta
        if self.l:
            self.l.delta += self.delta
        if self.r:
            self.r.delta += self.delta
        self.delta = 0
    
    def top(self):
        self.prop()
        return self.key

def merge(a, b):
    if not a or not b:
        return a if a else b
    a.prop()
    b.prop()
    if a.key.w > b.key.w:
        a, b = b, a
    a.l, a.r = a.r, merge(b, a.r)
    return a

def pop(a):
    a.prop()
    return merge(a.l, a.r)

def dmst(n, r, g):
    uf = RollbackUF(n)
    heap = [None] * n
    for e in g:
        heap[e.b] = merge(heap[e.b], Node(e))
    
    res = 0
    seen = [-1] * n
    path = [0] * n
    par = [0] * n
    seen[r] = r
    Q = [Edge(-1, -1, 0)] * n
    in_ = [Edge(-1, -1, 0)] * n
    comp = []
    cycs = deque()
    
    for s in range(n):
        u = s
        qi = 0
        
        while seen[u] < 0:
            if not heap[u]:
                return (-1, [])
            
            e = heap[u].top()
            heap[u].delta -= e.w
            heap[u] = pop(heap[u])
            Q[qi] = e
            path[qi] = u
            qi += 1
            seen[u] = s
            res += e.w
            u = uf.find(e.a)
            
            if seen[u] == s:  # found cycle, contract
                cyc = None
                end = qi
                time = uf.time()
                
                while True:
                    qi -= 1
                    w = path[qi]
                    cyc = merge(cyc, heap[w])
                    if not uf.join(u, w):
                        break
                
                u = uf.find(u)
                heap[u] = cyc
                seen[u] = -1
                cycs.appendleft((u, time, Q[qi:end]))
        
        for i in range(qi):
            in_[uf.find(Q[i].b)] = Q[i]
    
    for u, t, comp in cycs:  # restore sol (optional)
        uf.rollback(t)
        inEdge = in_[u]
        for e in comp:
            in_[uf.find(e.b)] = e
        in_[uf.find(inEdge.b)] = inEdge
    
    for i in range(n):
        par[i] = in_[i].a
    
    return (res, par)

