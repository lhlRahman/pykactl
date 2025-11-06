"""
 * Author: Simon Lindholm
 * Date: 2016-12-09
 * License: CC0
 * Source: http://www.mimuw.edu.pl/~mucha/pub/mucha_sankowski_focs04.pdf
 * Description: Matching for general graphs.
 * Fails with probability $N / mod$.
 * Time: O(N^3)
 * Status: not very well tested
"""

import random
from MatrixInverse_mod import matInv, mod, modpow

def generalMatching(N, ed):
    mat = [[0] * N for _ in range(N)]
    
    for pa in ed:
        a, b = pa
        r = random.randint(0, mod - 1)
        mat[a][b] = r
        mat[b][a] = (mod - r) % mod
    
    A = []
    r = matInv(A, [row[:] for row in mat])
    M = 2 * N - r
    assert r % 2 == 0
    
    if M != N:
        while True:
            mat = [[0] * M for _ in range(M)]
            for i in range(N):
                for j in range(N):
                    mat[i][j] = mat[i][j]
            for i in range(N):
                for j in range(N, M):
                    r = random.randint(0, mod - 1)
                    mat[i][j] = r
                    mat[j][i] = (mod - r) % mod
            A = []
            if matInv(A, mat) == M:
                break
    
    has = [1] * M
    ret = []
    
    for it in range(M // 2):
        fi = fj = -1
        found = False
        for i in range(M):
            if not has[i]:
                continue
            for j in range(i + 1, M):
                if A[i][j] and mat[i][j]:
                    fi = i
                    fj = j
                    found = True
                    break
            if found:
                break
        
        assert found
        
        if fj < N:
            ret.append((fi, fj))
        
        has[fi] = has[fj] = 0
        
        for sw in range(2):
            a = modpow(A[fi][fj], mod - 2)
            for i in range(M):
                if has[i] and A[i][fj]:
                    b = A[i][fj] * a % mod
                    for j in range(M):
                        A[i][j] = (A[i][j] - A[fi][j] * b) % mod
            fi, fj = fj, fi
    
    return ret

