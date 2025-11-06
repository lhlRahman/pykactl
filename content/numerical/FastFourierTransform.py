"""
 * Author: Ludo Pulles, chilli, Simon Lindholm
 * Date: 2019-01-09
 * License: CC0
 * Source: http://neerc.ifmo.ru/trains/toulouse/2017/fft2.pdf (do read, it's excellent)
   Accuracy bound from http://www.daemonology.net/papers/fft.pdf
 * Description: fft(a) computes $\hat f(k) = \sum_x a[x] \exp(2\pi i \cdot k x / N)$ for all $k$. N must be a power of 2.
   Useful for convolution:
   conv(a, b) = c, where $c[x] = \sum a[i]b[x-i]$.
   For convolution of complex numbers or more than two vectors: FFT, multiply
   pointwise, divide by n, reverse(start+1, end), FFT back.
   Rounding is safe if $(\sum a_i^2 + \sum b_i^2)\log_2{N} < 9\cdot10^{14}$
   (in practice $10^{16}$; higher for random inputs).
   Otherwise, use NTT/FFTMod.
 * Time: O(N \log N) with $N = |A|+|B|$ ($\tilde 1s$ for $N=2^{22}$)
 * Status: somewhat tested
 * Details: An in-depth examination of precision for both FFT and FFTMod can be found
 * here (https://github.com/simonlindholm/fft-precision/blob/master/fft-precision.md)
"""

import cmath

R = [complex(1, 0)] * 2
rt = [complex(1, 0)] * 2

def fft(a):
    n = len(a)
    L = n.bit_length() - 1
    
    global R, rt
    k = len(rt)
    while k < n:
        R = R + [complex(0, 0)] * k
        rt = rt + [complex(0, 0)] * k
        x = cmath.rect(1.0, cmath.pi / k)
        for i in range(k, 2 * k):
            rt[i] = R[i] = R[i // 2] * x if i & 1 else R[i // 2]
        k *= 2
    
    rev = [0] * n
    for i in range(n):
        rev[i] = (rev[i // 2] | (i & 1) << L) // 2
    
    for i in range(n):
        if i < rev[i]:
            a[i], a[rev[i]] = a[rev[i]], a[i]
    
    k = 1
    while k < n:
        for i in range(0, n, 2 * k):
            for j in range(k):
                z = rt[j + k] * a[i + j + k]
                a[i + j + k] = a[i + j] - z
                a[i + j] = a[i + j] + z
        k *= 2

def conv(a, b):
    if not a or not b:
        return []
    res_len = len(a) + len(b) - 1
    L = (res_len - 1).bit_length()
    n = 1 << L
    
    in_arr = [complex(a[i] if i < len(a) else 0, b[i] if i < len(b) else 0) for i in range(n)]
    fft(in_arr)
    
    for i in range(n):
        in_arr[i] = in_arr[i] * in_arr[i]
    
    out = [complex(0, 0)] * n
    for i in range(n):
        out[i] = in_arr[(-i) & (n - 1)] - in_arr[i].conjugate()
    
    fft(out)
    
    res = [out[i].imag / (4 * n) for i in range(res_len)]
    return res

