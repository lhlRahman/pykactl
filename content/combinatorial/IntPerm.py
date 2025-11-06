"""
 * Author: Simon Lindholm
 * Date: 2018-07-06
 * License: CC0
 * Description: Permutation -> integer conversion. (Not order preserving.)
 * Integer -> permutation can use a lookup table.
 * Time: O(n)
"""

def permToInt(v):
    use = 0
    r = 0
    for i, x in enumerate(v, 1):
        r = r * i + bin(use & -(1 << x)).count('1')
        use |= 1 << x  # (note: minus, not ~!)
    return r

