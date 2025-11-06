"""
 * Author: Simon Lindholm
 * Date: 2016-09-06
 * License: CC0
 * Source: me
 * Description: To get all uniquely determined values of $x$ back from SolveLinear, make the following changes:
 * Status: tested on kattis:equationsolverplus, stress-tested
"""

# Modify SolveLinear.py to use:
# for j in range(n):  # instead of for j in range(i+1, n)
#     if j != i:
#         ...
# 
# Then at the end:
# x = [undefined] * m
# for i in range(rank):
#     fail = False
#     for j in range(rank, m):
#         if abs(A[i][j]) > eps:
#             fail = True
#             break
#     if not fail:
#         x[col[i]] = b[i] / A[i][i]

