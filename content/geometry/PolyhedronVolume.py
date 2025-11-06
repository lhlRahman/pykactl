"""
 * Author: Mattias de Zalenski
 * Date: 2002-11-04
 * Description: Magic formula for the volume of a polyhedron. Faces should point outwards.
 * Status: tested
"""

def signedPolyVolume(p, trilist):
    v = 0
    for i in trilist:
        v += p[i.a].cross(p[i.b]).dot(p[i.c])
    return v / 6

