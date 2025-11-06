"""
 * Author: Simon Lindholm
 * Date: 2015-03-18
 * License: CC0
 * Source: https://software.intel.com/sites/landingpage/IntrinsicsGuide/
 * Description: Cheat sheet of SSE/AVX intrinsics, for doing arithmetic on several numbers at once.
 * Can provide a constant factor improvement of about 4, orthogonal to loop unrolling.
 * In Python, SIMD optimizations are not directly accessible. Use NumPy for vectorized operations instead.
 * Status: Not directly applicable to Python - use NumPy for vectorization
"""

# Not applicable to Python standard library.
# For vectorized operations in Python, use NumPy:
# import numpy as np
# result = np.sum(a * b)  # vectorized dot product
# result = np.where(a < b, a, 0)  # vectorized conditional

# Example using NumPy (not standard library, but closest equivalent):
# def filteredDotProduct(a, b):
#     import numpy as np
#     a = np.array(a, dtype=np.int16)
#     b = np.array(b, dtype=np.int16)
#     filtered = np.where(a < b, a, 0)
#     return np.sum(filtered * b, dtype=np.int64)

