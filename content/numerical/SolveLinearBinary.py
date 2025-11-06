"""
 * Author: Simon Lindholm
 * Date: 2016-08-27
 * License: CC0
 * Source: own work
 * Description: Solves $Ax = b$ over $\mathbb F_2$. If there are multiple solutions, one is returned arbitrarily.
 *  Returns rank, or -1 if no solutions. Destroys $A$ and $b$.
 * Time: O(n^2 m)
 * Status: bruteforce-tested for n, m <= 4
"""

def solveLinear(A, b, m):
    n = len(A)
    rank = 0
    col = list(range(m))
    
    for i in range(n):
        br = i
        while br < n and not any(A[br]):
            br += 1
        if br == n:
            for j in range(i, n):
                if b[j]:
                    return -1, []
            break
        
        bc = 0
        while bc < m and not A[br][bc]:
            bc += 1
        
        A[i], A[br] = A[br], A[i]
        b[i], b[br] = b[br], b[i]
        col[i], col[bc] = col[bc], col[i]
        
        for j in range(n):
            if A[j][i] != A[j][bc]:
                A[j][i], A[j][bc] = A[j][bc], A[j][i]
        
        for j in range(i + 1, n):
            if A[j][i]:
                b[j] ^= b[i]
                for k in range(m):
                    A[j][k] ^= A[i][k]
        rank += 1
    
    x = [0] * m
    for i in range(rank - 1, -1, -1):
        if b[i]:
            x[col[i]] = 1
            for j in range(i):
                b[j] ^= A[j][i]
    
    return rank, x  # (multiple solutions if rank < m)

