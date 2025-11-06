"""
 * Author: Ulf Lundstrom
 * Date: 2009-08-03
 * License: CC0
 * Source: My head
 * Description: Basic operations on square matrices.
 * Usage: A = Matrix(3)
 *  A.d = [[1,2,3], [4,5,6], [7,8,9]]
 *  vec = [1,2,3]
 *  vec = (A**N) * vec
 * Status: tested
"""

class Matrix:
    def __init__(self, n):
        self.n = n
        self.d = [[0] * n for _ in range(n)]
    
    def __mul__(self, other):
        if isinstance(other, Matrix):
            m = Matrix(self.n)
            for i in range(self.n):
                for j in range(self.n):
                    for k in range(self.n):
                        m.d[i][j] += self.d[i][k] * other.d[k][j]
            return m
        else:  # multiply with vector
            ret = [0] * self.n
            for i in range(self.n):
                for j in range(self.n):
                    ret[i] += self.d[i][j] * other[j]
            return ret
    
    def __pow__(self, p):
        assert p >= 0
        a = Matrix(self.n)
        for i in range(self.n):
            a.d[i][i] = 1
        b = Matrix(self.n)
        b.d = [row[:] for row in self.d]
        while p:
            if p & 1:
                a = a * b
            b = b * b
            p >>= 1
        return a

