"""
 * Author: Simon Lindholm
 * Date: 2015-03-19
 * License: CC0
 * Source: me
 * Description: Loop unrolling template for optimization.
 * In Python, loop unrolling is generally not beneficial and may hurt performance.
 * Python's interpreter overhead dominates, so focus on algorithmic improvements instead.
"""

# Not recommended for Python - loop unrolling doesn't provide benefits in Python
# due to interpreter overhead. The Python interpreter does not optimize unrolled loops.
# For performance-critical code, use NumPy vectorization or Cython instead.

# Original C++ pattern:
# while i & 3 and i < to: F  # for alignment
# while i + 4 <= to: F F F F  # unrolled
# while i < to: F

# Python equivalent (don't unroll):
# for i in range(from_, to):
#     # ... your code here

