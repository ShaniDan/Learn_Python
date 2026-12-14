# =============================================================================
#  LESSON 12 — Big O: how fast is your code?
# =============================================================================
#  📖 READ: CtCI Chapter VI "Big O" (PDF page 58). It's the most important
#  chapter in the book for the coding part of interviews. This lesson
#  summarizes it in Python; the book has many more worked examples.
#
#  Big O describes how the RUNNING TIME grows as the INPUT SIZE (n) grows.
#  Not seconds — the SHAPE of the growth.
# =============================================================================

import time


# --- 1. The common ones, fastest to slowest ------------------------------------------
#
#   O(1)        constant      dict lookup, list[i], append          n=1,000,000 → 1 step
#   O(log n)    logarithmic   binary search (halve each time)       → ~20 steps
#   O(n)        linear        one loop over the input               → 1,000,000 steps
#   O(n log n)  "n log n"     good sorting (sorted(), merge sort)   → ~20,000,000
#   O(n²)       quadratic     loop inside a loop over the input     → 1,000,000,000,000 😱
#   O(2ⁿ)       exponential   trying every subset                   → forget it


# --- 2. How to figure it out -----------------------------------------------------------

def first_item(items):          # O(1): same work no matter how big items is
    return items[0]

def total(items):               # O(n): touches each item once
    s = 0
    for x in items:
        s += x
    return s

def print_pairs(items):         # O(n²): for EACH item, loop over ALL items
    for a in items:
        for b in items:
            pass

def halve_until_one(n):         # O(log n): n is cut in half each step
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


# --- 3. The rules from the book ------------------------------------------------------------
#
#  RULE 1 — Drop constants.     O(2n) → O(n).   Two separate loops are still O(n).
#  RULE 2 — Drop the smaller terms.   O(n² + n) → O(n²).
#  RULE 3 — Different inputs get different letters!
#       for a in A:              for a in A:
#           ...                      for b in B:
#       for b in B:                      ...
#           ...
#       → O(A + B)  (one after the other: ADD)   → O(A * B)  (nested: MULTIPLY)
#  RULE 4 — Recursion that makes 2 calls per level, n levels deep → O(2ⁿ).
#           (book: "O(branches ^ depth)")
#  RULE 5 — Space counts too. Making a new list of size n = O(n) extra SPACE.


# --- 4. Hidden loops in Python! ⚠️ ------------------------------------------------------------
#  These look like one step but are really loops:
#     x in some_list        O(n)   — searches the whole list
#     x in some_set/dict    O(1)   — hash table ✓
#     some_list.index(x)    O(n)
#     some_list.insert(0,x) O(n)   — shifts everything over
#     some_list.pop(0)      O(n)   — same (use collections.deque instead)
#     s[a:b], list.copy()   O(size of the slice/copy)
#     sorted(x)             O(n log n)
#     s1 + s2 (strings)     O(len) — building a string with += in a loop can be O(n²)
#                                    → collect pieces in a list, then "".join(pieces)


# --- 5. See it with your own eyes -------------------------------------------------------------

def has_dup_slow(nums):         # O(n²)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False

def has_dup_fast(nums):         # O(n) using a set
    return len(set(nums)) != len(nums)

for n in [500, 1000, 2000]:
    data = list(range(n))       # no duplicates = worst case
    t = time.perf_counter(); has_dup_slow(data); slow = time.perf_counter() - t
    t = time.perf_counter(); has_dup_fast(data); fast = time.perf_counter() - t
    print(f"n={n:5}  slow: {slow:.4f}s   fast: {fast:.6f}s")
#  Doubling n → the slow one takes ~4x longer (n²). The fast one ~2x (n).


# --- 6. The book's optimization trick: "BUD" (Chapter VII, PDF page 72) -------------------------
#  When your solution is too slow, look for:
#     B ottlenecks         — the slowest step that limits everything
#     U nnecessary work    — computing things you don't need
#     D uplicated work     — computing the same thing again and again
#  The #1 fix: trade SPACE for TIME with a set/dict (exactly what has_dup_fast did).


# =============================================================================
#  EXERCISES PART A — write the Big O as a string, like "O(n)", "O(n^2)",
#  "O(log n)", "O(n log n)", "O(1)", "O(a + b)", "O(a * b)", "O(2^n)".
# =============================================================================

# A1.
#   def f(nums):
#       for x in nums: print(x)
#       for x in nums: print(x)
answer_1 = ...

# A2.
#   def f(nums):
#       for x in nums:
#           for y in nums:
#               print(x, y)
answer_2 = ...

# A3.  (a and b are two different lists)
#   def f(a, b):
#       for x in a:
#           for y in b:
#               print(x, y)
answer_3 = ...

# A4.
#   def f(n):
#       while n > 1:
#           n = n // 2
answer_4 = ...

# A5.
#   def f(nums):
#       return sorted(nums)[0]
answer_5 = ...

# A6.
#   def f(n):
#       if n <= 1: return 1
#       return f(n - 1) + f(n - 1)
answer_6 = ...

# A7.
#   def f(nums):
#       for x in nums:
#           if x in nums:        ← careful: nums is a LIST
#               print(x)
answer_7 = ...

# A8.
#   def f(d, keys):              ← d is a dict, keys is a list of length k
#       return [d[k] for k in keys]
answer_8 = ...


# =============================================================================
#  EXERCISES PART B — write FAST code. The checker gives each one a huge
#  input with a time limit, so an O(n²) solution will fail.
# =============================================================================

def has_duplicate(nums):
    """True if any value appears twice. Must be O(n)."""
    pass


def count_common(a, b):
    """How many DISTINCT values appear in both lists? Must be O(a + b)."""
    pass


def pair_sum_sorted(nums, target):
    """nums is SORTED ascending. Return True if any two different positions
    add up to target. Do it in O(n) time and O(1) extra space with two
    pointers: start one at each end; if the sum is too small, move the left
    pointer right; too big, move the right pointer left."""
    pass


def build_string(n):
    """Return the string "0,1,2,...,n-1" (numbers joined by commas).
    Must be fast for n = 1,000,000: build a list then use ",".join(...)."""
    pass
