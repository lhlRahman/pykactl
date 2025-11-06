"""
 * Author: Simon Lindholm
 * Date: 2015-02-04
 * License: CC0
 * Source: Johan Sannemo
 * Description: Poor man's optimization for unimodal functions.
 * Status: used with great success
"""

def hillClimb(start, f):
    cur = (f(start), start)
    jmp = 1e9
    while jmp > 1e-20:
        for _ in range(100):
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    p = [cur[1][0] + dx * jmp, cur[1][1] + dy * jmp]
                    cur = min(cur, (f(p), p))
        jmp /= 2
    return cur

