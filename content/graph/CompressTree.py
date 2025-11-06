"""
 * Author: Simon Lindholm
 * Date: 2016-01-14
 * License: CC0
 * Description: Given a rooted tree and a subset S of nodes, compute the minimal
 * subtree that contains all the nodes by adding all (at most $|S|-1$)
 * pairwise LCA's and compressing edges.
 * Returns a list of (par, orig\_index) representing a tree rooted at 0.
 * The root points to itself.
 * Time: $O(|S| \log |S|)$
 * Status: Tested at CodeForces
"""

from LCA import LCA

def compressTree(lca, subset):
    rev = [0] * len(lca.time)
    li = subset[:]
    T = lca.time
    
    li.sort(key=lambda a: T[a])
    m = len(li) - 1
    
    for i in range(m):
        a = li[i]
        b = li[i + 1]
        li.append(lca.lca(a, b))
    
    li.sort(key=lambda a: T[a])
    
    # Remove duplicates
    seen = set()
    unique_li = []
    for x in li:
        if x not in seen:
            seen.add(x)
            unique_li.append(x)
    li = unique_li
    
    for i in range(len(li)):
        rev[li[i]] = i
    
    ret = [(0, li[0])]
    for i in range(len(li) - 1):
        a = li[i]
        b = li[i + 1]
        ret.append((rev[lca.lca(a, b)], b))
    
    return ret

