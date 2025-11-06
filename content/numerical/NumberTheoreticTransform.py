"""
 * Author: chilli
 * Date: 2019-04-16
 * License: CC0
 * Source: based on KACTL's FFT
 * Description: ntt(a) computes $\hat f(k) = \sum_x a[x] g^{xk}$ for all $k$, where $g=\text{root}^{(mod-1)/N}$.
 * N must be a power of 2.
 * Useful for convolution modulo specific nice primes of the form $2^a b+1$,
 * where the convolution result has size at most $2^a$. For arbitrary modulo, see FFTMod.
   conv(a, b) = c, where $c[x] = \sum a[i]b[x-i]$.
   For manual convolution: NTT the inputs, multiply
   pointwise, divide by n, reverse(start+1, end), NTT back.
 * Inputs must be in [0, mod).
 * Time: O(N \log N)
 * Status: stress-tested
"""

mod = (119 << 23) + 1  # = 998244353
root = 62
# For p < 2^30 there is also e.g. 5 << 25, 7 << 26, 479 << 21
# and 483 << 21 (same root). The last two are > 10^9.

def modpow(b, e, m=mod):
    res = 1
    while e:
        if e & 1:
            res = res * b % m
        b = b * b % m
        e //= 2
    return res

rt = [1, 1]

def ntt(a):
    global rt
    n = len(a)
    L = n.bit_length() - 1
    
    k = len(rt)
    s = k.bit_length()
    while k < n:
        z = [1, modpow(root, mod >> s)]
        rt.extend([0] * k)
        for i in range(k, 2 * k):
            rt[i] = rt[i // 2] * z[i & 1] % mod
        k *= 2
        s += 1
    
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
                z = rt[j + k] * a[i + j + k] % mod
                a[i + j + k] = a[i + j] - z + (mod if z > a[i + j] else 0)
                a[i + j] = a[i + j] + z - mod if a[i + j] + z >= mod else a[i + j] + z
        k *= 2

def conv(a, b):
    if not a or not b:
        return []
    
    s = len(a) + len(b) - 1
    B = (s - 1).bit_length()
    n = 1 << B
    inv = modpow(n, mod - 2)
    
    L = a + [0] * (n - len(a))
    R = b + [0] * (n - len(b))
    out = [0] * n
    
    ntt(L)
    ntt(R)
    
    for i in range(n):
        out[(-i) & (n - 1)] = L[i] * R[i] % mod * inv % mod
    
    ntt(out)
    
    return out[:s]

