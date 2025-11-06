"""
 * Author: Stjepan Glavina
 * License: Unlicense
 * Source: https://github.com/stjepang/snippets/blob/master/min_rotation.cpp
 * Description: Finds the lexicographically smallest rotation of a string.
 * Time: O(N)
 * Usage:
 *  s = s[minRotation(s):] + s[:minRotation(s)]
 * Status: Stress-tested
"""

def minRotation(s):
    a, N = 0, len(s)
    s = s + s
    for b in range(N):
        for k in range(N):
            if a + k == b or s[a + k] < s[b + k]:
                b += max(0, k - 1)
                break
            if s[a + k] > s[b + k]:
                a = b
                break
    return a

