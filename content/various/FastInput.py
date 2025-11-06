"""
 * Author: chilli
 * License: CC0
 * Source: Own work
 * Description: Read an integer from stdin. In C++ this is about 5x as fast as cin/scanf.
 * Usage: In C++: ./a.out < input.txt
 * In Python: Use sys.stdin for fast input, or input() for typical cases.
 * Time: Python's input() is generally fast enough; for extreme cases use sys.stdin.buffer.
 * Status: In Python, use sys.stdin.readline() or sys.stdin.buffer.read()
"""

import sys

def readInt():
    return int(sys.stdin.readline())

def readInts():
    return list(map(int, sys.stdin.readline().split()))

# For maximum speed with large inputs:
# data = sys.stdin.buffer.read()
# Then parse data manually

