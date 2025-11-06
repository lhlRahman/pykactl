"""
 * Author: Chen Xing
 * Date: 2009-10-13
 * License: CC0
 * Source: N/A
 * Description: Flow algorithm with guaranteed complexity $O(VE^2)$. To get edge flow values, compare
 * capacities before and after, and take the positive values only.
 * Status: stress-tested
"""

def edmondsKarp(graph, source, sink):
    assert source != sink
    flow = 0
    par = [-1] * len(graph)
    q = [0] * len(graph)
    
    while True:
        par = [-1] * len(graph)
        par[source] = 0
        ptr = 1
        q[0] = source
        
        for i in range(ptr):
            x = q[i]
            for e_first, e_second in graph[x].items():
                if par[e_first] == -1 and e_second > 0:
                    par[e_first] = x
                    q[ptr] = e_first
                    ptr += 1
                    if e_first == sink:
                        break
            else:
                continue
            break
        else:
            return flow
        
        inc = 10**18
        y = sink
        while y != source:
            inc = min(inc, graph[par[y]][y])
            y = par[y]
        
        flow += inc
        y = sink
        while y != source:
            p = par[y]
            graph[p][y] -= inc
            if graph[p][y] <= 0:
                del graph[p][y]
            graph[y][p] = graph[y].get(p, 0) + inc
            y = p

