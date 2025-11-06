"""
 * Author: chilli, Takanori MAEHARA
 * Date: 2019-11-02
 * License: CC0
 * Source: https://github.com/spaghetti-source/algorithm/blob/master/geometry/rectilinear_mst.cc
 * Description: Given N points, returns up to 4*N edges, which are guaranteed
 * to contain a minimum spanning tree for the graph with edge weights w(p, q) =
 * |p.x - q.x| + |p.y - q.y|. Edges are in the form (distance, src, dst). Use a
 * standard MST algorithm on the result to find the final MST.
 * Time: O(N \log N)
 * Status: Stress-tested
"""

def manhattanMST(ps):
    id = list(range(len(ps)))
    edges = []
    for k in range(4):
        id.sort(key=lambda i: (ps[i] - ps[id[0]]).x - (ps[id[0]] - ps[i]).y)
        sweep = {}
        for i in id:
            keys_to_remove = []
            for key in sweep:
                if key >= -ps[i].y:
                    j = sweep[key]
                    d = ps[i] - ps[j]
                    if d.y > d.x:
                        break
                    edges.append([d.y + d.x, i, j])
                    keys_to_remove.append(key)
            for key in keys_to_remove:
                del sweep[key]
            sweep[-ps[i].y] = i
        for p in ps:
            if k & 1:
                p.x = -p.x
            else:
                p.x, p.y = p.y, p.x
    return edges

