# =============================================================================
#  LESSON 20 — Mixed practice: CtCI Chapters 16 (Moderate) & 17 (Hard)
# =============================================================================
#  📖 Moderate questions:   PDF page 193     ✅ solutions: PDF page 474
#  📖 Hard questions:       PDF page 198     ✅ solutions: PDF page 542
#  💡 Hints:                PDF page 691
#
#  No lecture this time — you have every tool you need. These problems
#  don't tell you WHICH technique to use; that's the real interview skill.
#  For each one, before coding:
#     • Write a brute-force idea and its Big O in a comment.
#     • Ask: would a set/dict help? Sorting? Two pointers? Recursion + memo?
#     • Then write the better version.
#
#  Toolbox recap:
#     dict/set (lesson 08)         two pointers (07, 12)       sorting (09, 19)
#     binary search (19)            recursion + memo (18)       stack/queue (15)
#     heapq — a "priority queue": heapq.heappush / heappop always give the
#             smallest item in O(log n). Handy for "smallest/largest K" problems.
# =============================================================================

import heapq
from collections import OrderedDict

h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(h, x)
print(heapq.heappop(h), heapq.heappop(h))      # 1 3   (always the smallest)
print(heapq.nsmallest(2, [5, 1, 8, 3]))        # [1, 3]

od = OrderedDict()                              # a dict that can reorder keys —
od["a"] = 1; od["b"] = 2                        # useful for 16.25 LRU Cache
od.move_to_end("a")                             # "a" is now the newest
print(list(od), od.popitem(last=False))         # ['b', 'a'] ('b', 2)  ← oldest removed


# =============================================================================
#  EXERCISES
# =============================================================================

def number_swapper(a, b):
    """16.1 Number Swapper — return (b, a), but WITHOUT a temporary variable
    and without Python's  a, b = b, a  trick. Use only + and - (or ^)
    on a and b themselves. (It's a puzzle about arithmetic.)"""
    pass


def factorial_zeros(n):
    """16.5 Factorial Zeros — how many zeros are at the END of n! ?
    factorial_zeros(10) -> 2   (10! = 3628800). Don't compute n! —
    each trailing zero comes from a 5 × 2 pair; count the factors of 5."""
    pass


def smallest_difference(a, b):
    """16.6 Smallest Difference — pick one number from each list so their
    difference is as small as possible; return that (non-negative) difference.
    [1, 3, 15, 11, 2], [23, 127, 235, 19, 8] -> 3   (11 and 8)
    Hint: sort both, then two pointers."""
    pass


def max_subarray_sum(nums):
    """16.17 Contiguous Sequence — largest sum of any non-empty run of
    neighboring numbers.  [2, -8, 3, -2, 4, -10] -> 5   (3, -2, 4)
    O(n) idea (Kadane's algorithm): keep a running sum; if it drops below 0,
    start over."""
    pass


def pairs_with_sum(nums, target):
    """16.24 Pairs with Sum — return all pairs (smaller, bigger) of values
    from DIFFERENT positions that add up to target, as a sorted list of
    tuples with no repeated pairs.
    pairs_with_sum([1, 5, 7, -1, 5], 6) -> [(-1, 7), (1, 5)]"""
    pass


class LRUCache:
    """16.25 LRU Cache — holds at most `capacity` keys. get(key) returns the
    value (or None) and marks the key as recently used. put(key, value)
    adds/updates; if that makes it too big, evict the LEAST recently used key.
    Both O(1). (OrderedDict above does the heavy lifting; the book builds it
    from a dict + doubly linked list — try that too!)"""

    def __init__(self, capacity):
        self.capacity = capacity

    def get(self, key):
        pass

    def put(self, key, value):
        pass


def missing_number(nums):
    """17.4 Missing Number (simplified) — nums has every integer from 0 to n
    except one (len(nums) == n). Find the missing one in O(n) time, O(1)
    extra space. (Math or XOR both work.)"""
    pass


def majority_element(nums):
    """17.10 Majority Element — return the value that makes up MORE than
    half of the list, or -1 if none. Bonus: O(n) time and O(1) space
    (look up the Boyer–Moore voting idea in the book's solution)."""
    pass


def smallest_k(nums, k):
    """17.14 Smallest K — return the k smallest numbers, sorted ascending."""
    pass


def masseuse(appointments):
    """17.16 The Masseuse — appointments are minutes for back-to-back
    requests; you can't take two NEIGHBORING ones. Return the max total
    minutes.  [30, 15, 60, 75, 45, 15, 15, 45] -> 180  (30 + 60 + 45 + 45)
    DP: best(i) = max(take i + best(i+2), skip i → best(i+1))."""
    pass


def histogram_volume(heights):
    """17.21 Volume of Histogram — bars of these heights, width 1. Pour water
    from above; how many units does it hold?
    [0, 0, 4, 0, 0, 6, 0, 0, 3, 0, 5, 0, 1, 0, 0, 0] -> 26
    Water above bar i = min(tallest on its left, tallest on its right) - heights[i]."""
    pass


def living_people(people):
    """16.10 Living People — people is a list of (birth_year, death_year)
    (both between 1900 and 2000, and someone counts as alive in both years).
    Return the year with the most people alive (earliest if there's a tie)."""
    pass
