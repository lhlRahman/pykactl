"""
 * Author: Philippe Legault
 * Date: 2016
 * License: MIT
 * Source: https://github.com/Bathlamos/delaunay-triangulation/
 * Description: Fast Delaunay triangulation.
 * Each circumcircle contains none of the input points.
 * There must be no duplicate points.
 * If all points are on a line, no triangles will be returned.
 * Should work for doubles as well, though there may be precision issues in 'circ'.
 * Returns triangles in order \{t[0][0], t[0][1], t[0][2], t[1][0], \dots\}, all counter-clockwise.
 * Time: O(n \log n)
 * Status: stress-tested
"""

arb = (10**18, 10**18)  # not equal to any other point

class Quad:
    def __init__(self):
        self.rot = None
        self.o = None
        self.p = arb
        self.mark = False
    
    def F(self):
        return self.r().p
    
    def r(self):
        return self.rot.rot
    
    def prev(self):
        return self.rot.o.rot
    
    def next(self):
        return self.r().prev()

H = None

def circ(p, a, b, c):  # is p in the circumcircle?
    p2 = p.dist2()
    A = a.dist2() - p2
    B = b.dist2() - p2
    C = c.dist2() - p2
    return p.cross(a, b) * C + p.cross(b, c) * A + p.cross(c, a) * B > 0

def makeEdge(orig, dest):
    global H
    if H:
        r = H
    else:
        r = Quad()
        r.rot = Quad()
        r.rot.rot = Quad()
        r.rot.rot.rot = Quad()
        r.rot.rot.rot.rot = r
    H = r.o
    r.r().r = lambda: r
    for i in range(4):
        r.p = arb
        r.o = r if i & 1 else r.r()
        r = r.rot
    r.p = orig
    r.F = lambda: dest
    return r

def splice(a, b):
    a.o.rot.o, b.o.rot.o = b.o.rot.o, a.o.rot.o
    a.o, b.o = b.o, a.o

def connect(a, b):
    q = makeEdge(a.F(), b.p)
    splice(q, a.next())
    splice(q.r(), b)
    return q

def rec(s):
    if len(s) <= 3:
        a = makeEdge(s[0], s[1])
        b = makeEdge(s[1], s[-1])
        if len(s) == 2:
            return (a, a.r())
        splice(a.r(), b)
        side = s[0].cross(s[1], s[2])
        c = connect(b, a) if side else None
        return ((c.r() if side < 0 else a), (c if side < 0 else b.r()))
    
    half = len(s) // 2
    ra, A = rec(s[:half])
    B, rb = rec(s[half:])
    
    while (B.p.cross(A.F(), A.p) < 0 and (A := A.next())) or \
          (A.p.cross(B.F(), B.p) > 0 and (B := B.r().o)):
        pass
    
    base = connect(B.r(), A)
    if A.p == ra.p:
        ra = base.r()
    if B.p == rb.p:
        rb = base
    
    def valid(e):
        return e.F().cross(base.F(), base.p) > 0
    
    while True:
        LC = base.r().o
        if valid(LC):
            while circ(LC.o.F(), base.F(), base.p, LC.F()):
                t = LC.o
                splice(LC, LC.prev())
                splice(LC.r(), LC.r().prev())
                LC.o = H
                H = LC
                LC = t
        
        RC = base.prev()
        if valid(RC):
            while circ(RC.prev().F(), base.F(), base.p, RC.F()):
                t = RC.prev()
                splice(RC, RC.prev())
                splice(RC.r(), RC.r().prev())
                RC.o = H
                H = RC
                RC = t
        
        if not valid(LC) and not valid(RC):
            break
        
        if not valid(LC) or (valid(RC) and circ(RC.F(), RC.p, LC.F(), LC.p)):
            base = connect(RC, base.r())
        else:
            base = connect(base.r(), LC.r())
    
    return (ra, rb)

def triangulate(pts):
    pts = sorted(pts)
    assert len(pts) == len(set(pts))
    if len(pts) < 2:
        return []
    
    e = rec(pts)[0]
    q = [e]
    qi = 0
    
    while e.o.F().cross(e.F(), e.p) < 0:
        e = e.o
    
    result = []
    c = e
    while True:
        c.mark = True
        result.append(c.p)
        q.append(c.r())
        c = c.next()
        if c == e:
            break
    
    pts = []
    while qi < len(q):
        e = q[qi]
        qi += 1
        if not e.mark:
            c = e
            while True:
                c.mark = True
                pts.append(c.p)
                q.append(c.r())
                c = c.next()
                if c == e:
                    break
    
    return pts

