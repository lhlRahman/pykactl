"""
 * Author: Simon Lindholm, chilli
 * Date: 2018-07-23
 * License: CC0
 * Source: http://codeforces.com/blog/entry/60737
 * Description: Hash map with mostly the same API as unordered\_map, but \tilde
 * 3x faster. Uses 1.5x memory.
 * Initial capacity must be a power of 2 (if provided).
"""

# Python's built-in dict is already a highly optimized hash map.
# For competitive programming, it's sufficient and fast.
# Example usage:
h = {}  # h = dict()
h[key] = value
# Access: value = h.get(key, default)
# Check existence: if key in h: ...

# For custom hashing to prevent attacks (like CodeForces hacking):
import time
RANDOM = int(time.time() * 1e9) & ((1 << 31) - 1)

class CustomHash:
    def __init__(self):
        self.RANDOM = RANDOM
    
    def __call__(self, x):
        x ^= self.RANDOM
        x ^= x >> 16
        x *= 0x85ebca6b
        x ^= x >> 13
        x *= 0xc2b2ae35
        x ^= x >> 16
        return x

# Use with: h = {} (Python dicts are already secure)

