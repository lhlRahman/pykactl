"""
 * Author: Simon Lindholm
 * Date: 2016-03-22
 * License: CC0
 * Source: hacKIT, NWERC 2015
 * Description: A set (not multiset!) with support for finding the n'th
 * element, and finding the index of an element.
 * To get a map, change \texttt{null\_type}.
 * Time: O(\log N)
"""

from sortedcontainers import SortedList

class Tree:
    def __init__(self):
        self.t = SortedList()
    
    def insert(self, x):
        self.t.add(x)
        return self.t.bisect_left(x)
    
    def lower_bound(self, x):
        idx = self.t.bisect_left(x)
        return idx if idx < len(self.t) else None
    
    def order_of_key(self, x):
        # Number of elements strictly less than x
        return self.t.bisect_left(x)
    
    def find_by_order(self, k):
        # k-th element (0-indexed)
        return self.t[k] if k < len(self.t) else None

# Example usage:
# t = Tree()
# t.insert(8)
# idx = t.insert(10)
# assert idx == t.lower_bound(9)
# assert t.order_of_key(10) == 1
# assert t.order_of_key(11) == 2
# assert t.find_by_order(0) == 8

