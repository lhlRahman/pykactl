"""
 * Author: Stjepan Glavina, chilli
 * Date: 2019-05-05
 * License: Unlicense
 * Source: https://github.com/stjepang/snippets/blob/master/convex_hull.cpp
 * Description:
\\\begin{minipage}{75mm}
Returns a vector of the points of the convex hull in counter-clockwise order.
Points on the edge of the hull between two other points are not considered part of the hull.
\end{minipage}
\begin{minipage}{15mm}
\vspace{-6mm}
\includegraphics[width=\textwidth]{content/geometry/ConvexHull}
\vspace{-6mm}
\end{minipage}
 * Time: O(n \log n)
 * Status: stress-tested, tested with kattis:convexhull
"""

def convexHull(pts):
    if len(pts) <= 1:
        return pts
    pts = sorted(pts)
    h = [None] * (len(pts) + 1)
    s = t = 0
    for _ in range(2):
        for p in pts:
            while t >= s + 2 and h[t - 2].cross(h[t - 1], p) <= 0:
                t -= 1
            h[t] = p
            t += 1
        t -= 1
        s = t
        pts.reverse()
    return h[:t - (t == 2 and h[0] == h[1])]

