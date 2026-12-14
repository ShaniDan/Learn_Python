# =============================================================================
#  LESSON 19 — CtCI Chapter 10: Sorting and Searching
# =============================================================================
#  📖 READ FIRST:   Chapter 10 intro + questions   PDF page 158
#  ✅ SOLUTIONS:    PDF page 408
#
#  In real Python code you just call sorted(). But interviewers ask you to
#  explain/implement sorts, and many questions are "binary search in disguise".
# =============================================================================


# --- 1. The sorts to know (book PDF page 158) -----------------------------------------------
#
#   Bubble / Selection sort   O(n²)       simple, slow — know the idea
#   Merge sort                O(n log n)  split in half, sort each half, merge
#   Quick sort                O(n log n)  average; pick a pivot, partition around it
#   Radix sort                O(kn)       for integers, digit by digit
#   Python's sorted()         O(n log n)  "Timsort" — use it in real life

def selection_sort(nums):
    nums = list(nums)
    for i in range(len(nums)):
        smallest = i
        for j in range(i + 1, len(nums)):       # find the smallest of the rest...
            if nums[j] < nums[smallest]:
                smallest = j
        nums[i], nums[smallest] = nums[smallest], nums[i]   # ...and put it at i
    return nums

print(selection_sort([5, 2, 9, 1]))     # [1, 2, 5, 9]


# --- 2. Binary search — O(log n) on SORTED data ----------------------------------------------
#  Look at the middle. Too small? The answer is in the right half. Too big?
#  The left half. Each step throws away half → log₂(1,000,000) ≈ 20 steps.

def binary_search_demo(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(binary_search_demo([1, 3, 5, 7, 9, 11], 7))     # 3

#  Python has it built in: import bisect; bisect.bisect_left(nums, target)


# =============================================================================
#  EXERCISES
# =============================================================================

def merge_sort(nums):
    """Return a NEW sorted list using merge sort (no sorted()/sort()).
    1. Base case: 0 or 1 items → already sorted.
    2. Split in half, merge_sort each half.
    3. Merge the two sorted halves (you wrote merge_sorted in lesson 07!)."""
    pass


def quick_sort(nums):
    """Return a NEW sorted list using quick sort (no sorted()/sort()).
    Pick a pivot (e.g. the middle item); make three lists: smaller, equal,
    bigger; return quick_sort(smaller) + equal + quick_sort(bigger)."""
    pass


def binary_search(nums, target):
    """Return the index of target in the sorted list nums, or -1.
    Write it yourself (no peeking at the demo above!). Must be O(log n)."""
    pass


def sorted_merge(a, b):
    """10.1 Sorted Merge — a and b are sorted. a has exactly len(b) extra
    None slots at its END. Merge b into a IN PLACE so a is fully sorted.
    Return nothing.   a = [1, 4, 7, None, None], b = [2, 9]  →  a = [1, 2, 4, 7, 9]
    Book trick: fill from the BACK, so you never overwrite unread items."""
    pass


def group_anagrams(words):
    """10.2 Group Anagrams — return the words reordered so anagrams are next
    to each other. ["cat", "dog", "tac", "god", "act"] ->
    e.g. ["cat", "tac", "act", "dog", "god"]   (group order doesn't matter)
    Hint: a dict from sorted-letters → list of words."""
    pass


def search_rotated(nums, target):
    """10.3 Search in Rotated Array — nums was sorted (distinct values) then
    rotated: [15, 16, 19, 20, 25, 1, 3, 4, 5, 7, 10, 14]. Return the index of
    target or -1, in O(log n).
    Key fact: at any mid, at least ONE half (lo..mid or mid..hi) is in normal
    sorted order. Check if target is inside that half's range."""
    pass


def sorted_matrix_search(matrix, target):
    """10.9 Sorted Matrix Search — every row and every column is sorted
    ascending. Return (row, col) of target, or None.
    Book idea: start at the TOP-RIGHT corner. If it's too big, move left;
    too small, move down. O(rows + cols)."""
    pass


def peaks_and_valleys(nums):
    """10.11 Peaks and Valleys — reorder nums IN PLACE so they alternate
    peak, valley, peak... : nums[0] >= nums[1] <= nums[2] >= nums[3] ...
    Return nothing. Many answers are valid; the checker verifies the pattern.
    Simple idea: sort, then swap pairs (1,2), (3,4)... Faster idea from the
    book: walk every other index and swap with the biggest neighbor."""
    pass


def first_bad_version(n, is_bad):
    """Binary-search-in-disguise (a favorite at Google/Meta): versions 1..n;
    once a version is bad, all later ones are bad. is_bad(v) tells you if v
    is bad (it's a function — call it!). Return the first bad version using
    as few calls as possible (the checker allows ~log2(n) + 2 calls)."""
    pass
