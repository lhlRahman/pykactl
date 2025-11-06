"""
 * Author: Simon Lindholm
 * License: CC0
 * Description: Add and remove intervals from a set of disjoint intervals.
 * Will merge the added interval with any overlapping intervals in the set when adding.
 * Intervals are [inclusive, exclusive).
 * Time: O(\log N)
 * Status: stress-tested
"""

from sortedcontainers import SortedList

class IntervalContainer:
    def __init__(self):
        self.intervals = SortedList()
    
    def addInterval(self, L, R):
        if L == R:
            return None
        idx = self.intervals.bisect_left((L, R))
        it = idx
        before = idx
        while it < len(self.intervals) and self.intervals[it][0] <= R:
            R = max(R, self.intervals[it][1])
            self.intervals.pop(it)
            before = it
        if it > 0:
            it -= 1
            if self.intervals[it][1] >= L:
                L = min(L, self.intervals[it][0])
                R = max(R, self.intervals[it][1])
                self.intervals.pop(it)
                before = it
        self.intervals.add((L, R))
        return (L, R)
    
    def removeInterval(self, L, R):
        if L == R:
            return
        interval = self.addInterval(L, R)
        r2 = interval[1]
        if interval[0] == L:
            self.intervals.remove(interval)
        else:
            self.intervals.remove(interval)
            self.intervals.add((interval[0], L))
        if R != r2:
            self.intervals.add((R, r2))

