"""
 * Author: Lucian Bicsi
 * Date: 2015-06-25
 * License: GNU Free Documentation License 1.2
 * Source: csacademy
 * Description: Transform to a basis with fast convolutions of the form
 * $\displaystyle c[z] = \sum\nolimits_{z = x \oplus y} a[x] \cdot b[y]$,
 * where $\oplus$ is one of AND, OR, XOR. The size of $a$ must be a power of two.
 * Time: O(N \log N)
 * Status: stress-tested
"""

def FST(a, inv):
    n = len(a)
    step = 1
    while step < n:
        for i in range(0, n, 2 * step):
            for j in range(i, i + step):
                u, v = a[j], a[j + step]
                if inv:
                    a[j], a[j + step] = v - u, u  # AND
                else:
                    a[j], a[j + step] = v, u + v  # AND
                # if inv:  # OR
                #     a[j], a[j + step] = v, u - v
                # else:
                #     a[j], a[j + step] = u + v, u
                # a[j], a[j + step] = u + v, u - v  # XOR
        step *= 2
    # if inv:  # XOR only
    #     for i in range(n):
    #         a[i] //= n

def conv(a, b):
    a = a[:]
    b = b[:]
    FST(a, False)
    FST(b, False)
    for i in range(len(a)):
        a[i] *= b[i]
    FST(a, True)
    return a

