"""
 * Author: Simon Lindholm
 * Date: 2016-07-24
 * License: CC0
 * Source: Russian page
 * Description: Pre-computation of modular inverses. Assumes LIM $\le$ mod and that mod is a prime.
 * Status: Works
"""

mod = 1000000007
LIM = 200000

inv = [0] * LIM
inv[1] = 1
for i in range(2, LIM):
    inv[i] = mod - (mod // i) * inv[mod % i] % mod

