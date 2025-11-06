"""
 * Author: Simon Lindholm
 * Date: 2019-12-28
 * License: CC0
 * Source: https://github.com/hoke-t/tamu-kactl/blob/master/content/data-structures/MoQueries.h
 * Description: Answer interval or tree path queries by finding an approximate TSP through the queries,
 * and moving from one query to the next by adding/removing points at the ends.
 * If values are on tree edges, change \texttt{step} to add/remove the edge $(a, c)$ and remove the initial \texttt{add} call (but keep \texttt{in}).
 * Time: O(N \sqrt Q)
 * Status: stress-tested
"""

def add(ind, end):
    pass  # add a[ind] (end = 0 or 1)

def delete(ind, end):
    pass  # remove a[ind]

def calc():
    pass  # compute current answer

def mo(Q):
    L = R = 0
    blk = 350  # ~N/sqrt(Q)
    s = list(range(len(Q)))
    res = [0] * len(Q)
    
    def K(x):
        return (x[0] // blk, x[1] ^ (-(x[0] // blk & 1)))
    
    s.sort(key=lambda i: K(Q[i]))
    
    for qi in s:
        q = Q[qi]
        while L > q[0]:
            L -= 1
            add(L, 0)
        while R < q[1]:
            add(R, 1)
            R += 1
        while L < q[0]:
            delete(L, 0)
            L += 1
        while R > q[1]:
            R -= 1
            delete(R, 1)
        res[qi] = calc()
    
    return res

def moTree(Q, ed, root=0):
    N = len(ed)
    pos = [0, 0]
    blk = 350  # ~N/sqrt(Q)
    s = list(range(len(Q)))
    res = [0] * len(Q)
    I = [0] * N
    L = [0] * N
    R = [0] * N
    in_ = [0] * N
    par = [0] * N
    
    add(0, 0)
    in_[0] = 1
    idx = [0]
    
    def dfs(x, p, dep):
        par[x] = p
        L[x] = N
        if dep:
            I[x] = idx[0]
            idx[0] += 1
        for y in ed[x]:
            if y != p:
                dfs(y, x, not dep)
        if not dep:
            I[x] = idx[0]
            idx[0] += 1
        R[x] = N
    
    dfs(root, -1, False)
    
    def K(x):
        return (I[x[0]] // blk, I[x[1]] ^ (-(I[x[0]] // blk & 1)))
    
    s.sort(key=lambda i: K(Q[i]))
    
    for qi in s:
        for end in range(2):
            a = pos[end]
            b = Q[qi][end]
            path = []
            
            def step(c):
                nonlocal a
                if in_[c]:
                    delete(a, end)
                    in_[a] = 0
                else:
                    add(c, end)
                    in_[c] = 1
                a = c
            
            while not (L[b] <= L[a] and R[a] <= R[b]):
                path.append(b)
                b = par[b]
            
            while a != b:
                step(par[a])
            
            for i in range(len(path) - 1, -1, -1):
                step(path[i])
            
            if end:
                res[qi] = calc()
    
    return res

