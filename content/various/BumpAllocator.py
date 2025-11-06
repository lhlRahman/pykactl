"""
 * Author: Simon Lindholm
 * Date: 2015-09-12
 * License: CC0
 * Source: me
 * Description: When you need to dynamically allocate many objects and don't care about freeing them.
 * In C++, "new X" has an overhead of something like 0.05us + 16 bytes per allocation.
 * In Python, memory management is automatic, so this optimization is not applicable.
 * Status: Not applicable to Python
"""

# Not applicable to Python - Python handles memory management automatically.
# This is a C++-specific optimization technique for reducing allocation overhead.

