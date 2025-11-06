"""
 * Author: Ulf Lundstrom, Simon Lindholm
 * Date: 2009-08-15
 * License: CC0
 * Source: https://en.wikipedia.org/wiki/Tridiagonal_matrix_algorithm
 * Description: Solves tridiagonal system of equations.
 * See header comments in C++ version for full mathematical description.
 * Fails if the solution is not unique.
 * If $|d_i| > |p_i| + |q_{i-1}|$ for all $i$, or $|d_i| > |p_{i-1}| + |q_i|$, or the matrix is positive definite,
 * the algorithm is numerically stable and neither tr nor the check for diag[i] == 0 is needed.
 * Time: O(N)
 * Status: Brute-force tested mod 5 and 7 and stress-tested for real matrices obeying the criteria above.
"""

def tridiagonal(diag, super_, sub, b):
    n = len(b)
    tr = [0] * n
    i = 0
    while i < n - 1:
        if abs(diag[i]) < 1e-9 * abs(super_[i]):  # diag[i] == 0
            b[i + 1] -= b[i] * diag[i + 1] / super_[i]
            if i + 2 < n:
                b[i + 2] -= b[i] * sub[i + 1] / super_[i]
            diag[i + 1] = sub[i]
            i += 1
            tr[i] = 1
        else:
            diag[i + 1] -= super_[i] * sub[i] / diag[i]
            b[i + 1] -= b[i] * sub[i] / diag[i]
        i += 1
    
    for i in range(n - 1, -1, -1):
        if tr[i]:
            b[i], b[i - 1] = b[i - 1], b[i]
            diag[i - 1] = diag[i]
            b[i] /= super_[i - 1]
        else:
            b[i] /= diag[i]
            if i:
                b[i - 1] -= b[i] * super_[i - 1]
    
    return b

