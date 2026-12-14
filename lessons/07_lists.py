# =============================================================================
#  LESSON 07 — Lists (Python's arrays)
# =============================================================================
#  CtCI Chapter 1 is "Arrays and Strings". In Python the array is called a
#  LIST — and unlike Java's arrays in the book, lists can grow and shrink.
# =============================================================================


# --- 1. Creating and reading lists ---------------------------------------------------

nums = [5, 3, 8, 1]
names = ["Ann", "Bo", "Cy"]
empty = []
mixed = [1, "two", 3.0, True]     # allowed, but usually lists hold one kind of thing

print(nums[0], nums[-1])          # 5 1  — indexing works just like strings
print(nums[1:3])                  # [3, 8] — so does slicing
print(len(nums))                  # 4
print(8 in nums)                  # True


# --- 2. Lists CAN be changed ("mutable") — unlike strings -------------------------

nums[0] = 50
print(nums)                       # [50, 3, 8, 1]

nums.append(9)                    # add to the end            → [50, 3, 8, 1, 9]
nums.insert(0, 7)                 # insert at index 0         → [7, 50, 3, 8, 1, 9]
last = nums.pop()                 # remove & return the last  → 9
first = nums.pop(0)               # remove & return index 0   → 7
nums.remove(50)                   # remove the first 50       → [3, 8, 1]
print(nums, last, first)


# --- 3. Looping over lists -----------------------------------------------------------------

for name in names:
    print("Hi", name)

for i in range(len(names)):           # when you need the index
    print(i, names[i])

for i, name in enumerate(names):      # nicer way to get index AND value
    print(i, name)


# --- 4. Handy built-ins ------------------------------------------------------------------------

scores = [70, 95, 82]
print(sum(scores), max(scores), min(scores))    # 247 95 70
print(sorted(scores))         # [70, 82, 95]  — returns a NEW sorted list
print(sorted(scores, reverse=True))
scores.sort()                 # sorts the list IN PLACE (changes it, returns None)
print(scores)
print(list("abc"))            # ['a', 'b', 'c']  string → list of chars
print("".join(["a", "b"]))    # "ab"             list of chars → string
print([0] * 5)                # [0, 0, 0, 0, 0]


# --- 5. ⚠️ The aliasing trap ------------------------------------------------------------------
#  Assigning a list to another name does NOT copy it — both names point to
#  the SAME list.

a = [1, 2, 3]
b = a           # b is the same list as a
b.append(4)
print(a)        # [1, 2, 3, 4]   ← a changed too!
c = a.copy()    # a real copy (or a[:])
c.append(5)
print(a, c)     # [1, 2, 3, 4] [1, 2, 3, 4, 5]


# --- 6. Lists of lists = a grid / matrix -------------------------------------------------------
#  Used in CtCI 1.7 (Rotate Matrix) and 1.8 (Zero Matrix).

grid = [
    [1, 2, 3],
    [4, 5, 6],
]
print(grid[1][2])           # 6   → row 1, column 2
rows, cols = len(grid), len(grid[0])
for r in range(rows):
    for c in range(cols):
        print(grid[r][c], end=" ")
print()

#  ⚠️ Make an empty grid like this:   [[0] * cols for _ in range(rows)]
#     NOT like this:                   [[0] * cols] * rows   (all rows are the same list!)


# --- 7. List comprehensions — build a list in one line --------------------------------------
#   [expression  for item in iterable  if condition]

squares = [x * x for x in range(5)]             # [0, 1, 4, 9, 16]
evens = [x for x in range(10) if x % 2 == 0]    # [0, 2, 4, 6, 8]
upper = [n.upper() for n in names]              # ['ANN', 'BO', 'CY']
print(squares, evens, upper)


# =============================================================================
#  EXERCISES
# =============================================================================

def find_max(nums):
    """Return the largest number WITHOUT using max(). Assume nums isn't empty.
    find_max([3, 9, 2]) -> 9"""
    pass


def count_evens(nums):
    """Return how many numbers in the list are even."""
    pass


def reverse_list(nums):
    """Return a NEW list with the items in reverse order, using a loop.
    reverse_list([1, 2, 3]) -> [3, 2, 1]"""
    pass


def reverse_in_place(nums):
    """Reverse the list IN PLACE by swapping items from both ends toward the
    middle (the 'two pointers' technique — used everywhere in interviews).
    Return nothing.  Hint: Python can swap with  a, b = b, a"""
    pass


def remove_duplicates(nums):
    """Return a new list without duplicates, keeping the first occurrence order.
    remove_duplicates([3, 1, 3, 2, 1]) -> [3, 1, 2]"""
    pass


def squares_of_odds(nums):
    """Using a list comprehension, return the squares of only the odd numbers.
    squares_of_odds([1, 2, 3, 4, 5]) -> [1, 9, 25]"""
    pass


def second_largest(nums):
    """Return the second-largest DISTINCT value, or None if there isn't one.
    second_largest([4, 1, 4, 3]) -> 3       second_largest([5, 5]) -> None"""
    pass


def make_grid(rows, cols, value):
    """Return a rows x cols grid (list of lists) filled with value.
    make_grid(2, 3, 0) -> [[0, 0, 0], [0, 0, 0]]
    (The rows must be separate lists! See section 6.)"""
    pass


def column(grid, c):
    """Return column c of the grid as a list.
    column([[1, 2], [3, 4], [5, 6]], 1) -> [2, 4, 6]"""
    pass


def merge_sorted(a, b):
    """a and b are each sorted. Return ONE sorted list with all their items,
    WITHOUT calling sort()/sorted(). Use two indexes i and j that walk through
    a and b, always taking the smaller item. (This is the heart of merge sort,
    lesson 19, and CtCI 10.1 'Sorted Merge'.)
    merge_sorted([1, 4, 9], [2, 3, 10]) -> [1, 2, 3, 4, 9, 10]"""
    pass
