"""
 * Author: Stanford
 * Date: Unknown
 * Source: Stanford Notebook
 * Description: KD-tree (2d, can be extended to 3d)
 * Status: Tested on excellentengineers
"""

INF = 10**18

def on_x(a, b):
    return a.x < b.x

def on_y(a, b):
    return a.y < b.y

class Node:
    def __init__(self, vp):
        self.pt = vp[0]
        self.x0 = INF
        self.x1 = -INF
        self.y0 = INF
        self.y1 = -INF
        self.first = None
        self.second = None
        
        for p in vp:
            self.x0 = min(self.x0, p.x)
            self.x1 = max(self.x1, p.x)
            self.y0 = min(self.y0, p.y)
            self.y1 = max(self.y1, p.y)
        
        if len(vp) > 1:
            # split on x if width >= height (not ideal...)
            vp = sorted(vp, key=lambda p: p.x if self.x1 - self.x0 >= self.y1 - self.y0 else p.y)
            # divide by taking half the array for each child (not
            # best performance with many duplicates in the middle)
            half = len(vp) // 2
            self.first = Node(vp[:half])
            self.second = Node(vp[half:])
    
    def distance(self, p):  # min squared distance to a point
        x = self.x0 if p.x < self.x0 else (self.x1 if p.x > self.x1 else p.x)
        y = self.y0 if p.y < self.y0 else (self.y1 if p.y > self.y1 else p.y)
        return (type(p)(x, y) - p).dist2()

class KDTree:
    def __init__(self, vp):
        self.root = Node(vp[:])
    
    def search(self, node, p):
        if not node.first:
            # uncomment if we should not find the point itself:
            # if p == node.pt: return (INF, type(p)())
            return ((p - node.pt).dist2(), node.pt)
        
        f = node.first
        s = node.second
        bfirst = f.distance(p)
        bsec = s.distance(p)
        if bfirst > bsec:
            bsec, bfirst = bfirst, bsec
            f, s = s, f
        
        # search closest side first, other side if needed
        best = self.search(f, p)
        if bsec < best[0]:
            best = min(best, self.search(s, p))
        return best
    
    # find nearest point to a point, and its squared distance
    # (requires an arbitrary operator< for Point)
    def nearest(self, p):
        return self.search(self.root, p)

