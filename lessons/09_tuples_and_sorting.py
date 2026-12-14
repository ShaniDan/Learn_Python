# =============================================================================
#  LESSON 09 — Tuples, unpacking, zip, and sorting with a key
# =============================================================================
#  Small tools that make interview code short and clear.
# =============================================================================


# --- 1. Tuples: like lists, but can't be changed ------------------------------------

point = (3, 4)
print(point[0], point[1])     # 3 4
# point[0] = 5                # TypeError — tuples are immutable
#  Use tuples for small fixed groups: a coordinate (row, col), a pair, a record.
#  Because they're immutable, tuples can be dict keys and set items — lists can't.

visited = {(0, 0), (0, 1)}    # a set of grid cells — used in graph/grid problems
print((0, 1) in visited)      # True


# --- 2. Unpacking ------------------------------------------------------------------------------

x, y = point                  # x = 3, y = 4
a, b = 1, 2
a, b = b, a                   # swap in one line!
print(a, b)                   # 2 1

def min_and_max(nums):
    return min(nums), max(nums)     # returning two values = returning a tuple

lo, hi = min_and_max([4, 1, 9])
print(lo, hi)                       # 1 9

first, *rest = [1, 2, 3, 4]         # first = 1, rest = [2, 3, 4]
print(first, rest)


# --- 3. enumerate and zip --------------------------------------------------------------------

for i, letter in enumerate("abc"):
    print(i, letter)                    # 0 a / 1 b / 2 c

names = ["Ann", "Bo"]
scores = [90, 85]
for name, score in zip(names, scores):  # walk two lists side by side
    print(name, score)
print(dict(zip(names, scores)))         # {'Ann': 90, 'Bo': 85}


# --- 4. Sorting with a key --------------------------------------------------------------------
#  sorted(items, key=f)  sorts by f(item) instead of by the item itself.
#  "lambda x: ..." is a tiny one-line function with no name.

words = ["banana", "Kiwi", "apple", "fig"]
print(sorted(words))                          # ['Kiwi', 'apple', ...] uppercase sorts first!
print(sorted(words, key=str.lower))           # case-insensitive
print(sorted(words, key=len))                 # by length: fig, Kiwi, apple, banana
print(sorted(words, key=lambda w: w[-1]))     # by LAST letter

people = [("Ann", 31), ("Bo", 25), ("Cy", 31)]
print(sorted(people, key=lambda p: p[1]))                # by age
print(sorted(people, key=lambda p: (-p[1], p[0])))       # age high→low, then name A→Z
print(max(people, key=lambda p: p[1]))                   # oldest — max/min take key too


# --- 5. Sorting a string's letters: the anagram trick ---------------------------------------
#  Two words are anagrams if their sorted letters match.
#  (CtCI 1.2 Check Permutation, 10.2 Group Anagrams)

print(sorted("listen"))                       # ['e', 'i', 'l', 'n', 's', 't']
print("".join(sorted("listen")) == "".join(sorted("silent")))     # True


# --- 6. any() and all() --------------------------------------------------------------------------

nums = [2, 4, 6]
print(all(n % 2 == 0 for n in nums))      # True — every one is even
print(any(n > 5 for n in nums))           # True — at least one is > 5


# =============================================================================
#  EXERCISES
# =============================================================================

def swap_pair(pair):
    """Given a tuple (a, b), return (b, a)."""
    pass


def min_max(nums):
    """Return a tuple (smallest, largest). Assume nums is not empty."""
    pass


def sort_by_length(words):
    """Return the words sorted shortest-first. Words of equal length keep
    their original order (sorted() does that automatically).
    sort_by_length(["ccc", "a", "bb"]) -> ["a", "bb", "ccc"]"""
    pass


def sort_students(students):
    """students is a list of (name, grade) tuples. Return them sorted by
    grade from HIGHEST to lowest; ties broken by name A→Z.
    [("Bo", 90), ("Ann", 90), ("Cy", 95)] -> [("Cy", 95), ("Ann", 90), ("Bo", 90)]"""
    pass


def are_anagrams(a, b):
    """True if a and b are anagrams (ignore case). Use sorting.
    are_anagrams("Listen", "Silent") -> True"""
    pass


def pair_up(keys, values):
    """Return a dict built from two lists.  pair_up(["a","b"], [1, 2]) -> {"a": 1, "b": 2}"""
    pass


def manhattan_distance(p, q):
    """p and q are (x, y) tuples. Return |x1 - x2| + |y1 - y2|.
    Use unpacking:  x1, y1 = p"""
    pass


def all_positive(nums):
    """True if every number is > 0 (use all()). An empty list counts as True."""
    pass


def neighbors(cell, rows, cols):
    """cell is (r, c) in a grid with the given size. Return a list of the
    up/down/left/right neighbor cells that are inside the grid, in the order
    up, down, left, right.   neighbors((0, 0), 3, 3) -> [(1, 0), (0, 1)]
    (You'll use this in grid problems like CtCI 8.2 Robot in a Grid.)"""
    pass
