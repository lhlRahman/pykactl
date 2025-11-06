"""
 * Author: Ulf Lundstrom
 * Date: 2009-03-21
 * License: CC0
 * Source:
 * Description:\\
\begin{minipage}{75mm}
 Returns a vector with the vertices of a polygon with everything to the left of the line going from s to e cut away.
\end{minipage}
\begin{minipage}{15mm}
\vspace{-6mm}
\includegraphics[width=\textwidth]{content/geometry/PolygonCut}
\vspace{-6mm}
\end{minipage}
 * Usage:
 * 	p = [...]
 * 	p = polygonCut(p, P(0,0), P(1,0))
 * Status: tested but not extensively
"""

def polygonCut(poly, s, e):
    res = []
    for i in range(len(poly)):
        cur = poly[i]
        prev = poly[i - 1] if i else poly[-1]
        a = s.cross(e, cur)
        b = s.cross(e, prev)
        if (a < 0) != (b < 0):
            res.append(cur + (prev - cur) * (a / (a - b)))
        if a < 0:
            res.append(cur)
    return res

