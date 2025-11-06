"""
 * Author: Per Austrin, Ulf Lundstrom
 * Date: 2009-04-09
 * License: CC0
 * Source:
 * Description:\\
\begin{minipage}{75mm}
 Apply the linear transformation (translation, rotation and scaling) which takes line p0-p1 to line q0-q1 to point r.
\end{minipage}
\begin{minipage}{15mm}
\vspace{-8mm}
\includegraphics[width=\textwidth]{content/geometry/linearTransformation}
\vspace{-2mm}
\end{minipage}
 * Status: not tested
"""

def linearTransformation(p0, p1, q0, q1, r):
    dp = p1 - p0
    dq = q1 - q0
    num = type(p0)(dp.cross(dq), dp.dot(dq))
    return q0 + type(p0)((r - p0).cross(num), (r - p0).dot(num)) / dp.dist2()

