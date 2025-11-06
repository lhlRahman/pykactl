"""
 * Author: Ulf Lundstrom
 * Date: 2009-04-08
 * License: CC0
 * Source:
 * Description: Returns the center of mass for a polygon.
 * Time: O(n)
 * Status: Tested
"""

def polygonCenter(v):
    res = type(v[0])(0, 0)
    A = 0
    i = 0
    j = len(v) - 1
    while i < len(v):
        res = res + (v[i] + v[j]) * v[j].cross(v[i])
        A += v[j].cross(v[i])
        j = i
        i += 1
    return res / A / 3

