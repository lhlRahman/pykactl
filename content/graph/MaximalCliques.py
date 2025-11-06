"""
 * Author: Simon Lindholm
 * Date: 2018-07-18
 * License: CC0
 * Source: https://en.wikipedia.org/wiki/Bron%E2%80%93Kerbosch_algorithm
 * Description: Runs a callback for all maximal cliques in a graph (given as a
 * symmetric bitset matrix; self-edges not allowed). Callback is given a bitset
 * representing the maximal clique.
 * Time: O(3^{n/3}), much faster for sparse graphs
 * Status: stress-tested
"""

def cliques(eds, f, P=None, X=None, R=None):
    if P is None:
        P = (1 << len(eds)) - 1  # All nodes
    if X is None:
        X = 0
    if R is None:
        R = 0
    
    if P == 0:
        if X == 0:
            f(R)
        return
    
    # Find first set bit in (P | X)
    comb = P | X
    q = (comb & -comb).bit_length() - 1 if comb else -1
    
    if q == -1:
        if X == 0:
            f(R)
        return
    
    cands = P & ~eds[q]
    
    for i in range(len(eds)):
        if cands & (1 << i):
            new_R = R | (1 << i)
            new_P = P & eds[i]
            new_X = X & eds[i]
            cliques(eds, f, new_P, new_X, new_R)
            P &= ~(1 << i)
            X |= (1 << i)

