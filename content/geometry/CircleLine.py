"""
 * Author: Victor Lecomte, chilli
 * Date: 2019-10-29
 * License: CC0
 * Source: https://vlecomte.github.io/cp-geo.pdf
 * Description: Finds the intersection between a circle and a line.
 * Returns a vector of either 0, 1, or 2 intersection points.
 * P is intended to be Point<double>.
 * Status: unit tested
"""

from math import sqrt

def circleLine(c, r, a, b):
    ab = b - a
    p = a + ab * (c - a).dot(ab) / ab.dist2()
    s = a.cross(b, c)
    h2 = r * r - s * s / ab.dist2()
    if h2 < 0:
        return []
    if h2 == 0:
        return [p]
    h = ab.unit() * sqrt(h2)
    return [p - h, p + h]

