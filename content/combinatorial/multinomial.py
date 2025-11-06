"""
 * Author: Mattias de Zalenski, Fredrik Niemelä, Per Austrin, Simon Lindholm
 * Date: 2002-09-26
 * Source: Max Bennedich
 * Description: Computes $\displaystyle \binom{k_1 + \dots + k_n}{k_1, k_2, \dots, k_n} = \frac{(\sum k_i)!}{k_1!k_2!...k_n!}$.
 * Status: Tested on kattis:lexicography
"""

def multinomial(v):
    c = 1
    m = 1 if not v else v[0]
    for i in range(1, len(v)):
        for j in range(v[i]):
            c = c * (m + 1) // (j + 1)
            m += 1
    return c

