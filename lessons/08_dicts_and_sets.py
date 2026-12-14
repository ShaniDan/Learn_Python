# =============================================================================
#  LESSON 08 — Dictionaries and sets (hash tables!)
# =============================================================================
#  📖 CtCI Chapter 1 opens with "Hash Tables" (PDF page 100). The book says a
#  hash table is one of the most important structures for interviews — it
#  lets you look things up in O(1) time (lesson 12 explains what that means).
#  In Python, hash tables are built in: dict and set.
# =============================================================================


# --- 1. Dictionaries map KEYS to VALUES ------------------------------------------------

ages = {"Ann": 31, "Bo": 25}
print(ages["Ann"])          # 31
ages["Cy"] = 40             # add a new key
ages["Bo"] = 26             # change an existing one
del ages["Ann"]             # remove a key
print(ages)                 # {'Bo': 26, 'Cy': 40}
print("Bo" in ages)         # True — checks KEYS, and it's fast (O(1))
print(len(ages))            # 2

# print(ages["Zed"])        # KeyError! The key doesn't exist.
print(ages.get("Zed"))      # None — .get() is safe
print(ages.get("Zed", 0))   # 0    — with a default value


# --- 2. Looping over a dict ---------------------------------------------------------------

for name in ages:                   # loops over keys
    print(name)
for name, age in ages.items():      # keys AND values
    print(name, age)
print(list(ages.keys()), list(ages.values()))


# --- 3. THE pattern: counting things with a dict ------------------------------------
#  You'll use this in CtCI 1.2 (Check Permutation), 1.4 (Palindrome
#  Permutation), 10.2 (Group Anagrams) and many more.

counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)               # {'b': 1, 'a': 3, 'n': 2}

# Python also has a ready-made counter:
from collections import Counter
print(Counter("banana"))    # Counter({'a': 3, 'n': 2, 'b': 1})


# --- 4. Grouping things with a dict of lists -----------------------------------------

words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = {}
for w in words:
    first = w[0]
    if first not in by_letter:
        by_letter[first] = []
    by_letter[first].append(w)
print(by_letter)    # {'a': ['apple', 'avocado'], 'b': [...], 'c': ['cherry']}


# --- 5. Sets: unique items, fast "is it in here?" ------------------------------------

seen = set()            # NOTE: {} makes an empty DICT, not a set
seen.add(3)
seen.add(5)
seen.add(3)             # already there — nothing happens
print(seen)             # {3, 5}
print(5 in seen)        # True (O(1) — much faster than searching a list)
seen.remove(5)

print(set([1, 2, 2, 3, 3, 3]))      # {1, 2, 3}  — quick way to drop duplicates
a, b = {1, 2, 3}, {2, 3, 4}
print(a & b)    # {2, 3}       intersection (in both)
print(a | b)    # {1, 2, 3, 4} union (in either)
print(a - b)    # {1}          difference


# --- 6. The "seen" pattern ---------------------------------------------------------------------
#  Walk through items once, remembering what you've seen in a set.

def has_duplicate(items):
    seen = set()
    for x in items:
        if x in seen:
            return True
        seen.add(x)
    return False

print(has_duplicate([1, 2, 3, 2]))      # True


# =============================================================================
#  EXERCISES
# =============================================================================

def char_counts(s):
    """Return a dict mapping each character to how many times it appears.
    char_counts("hello") -> {"h": 1, "e": 1, "l": 2, "o": 1}"""
    pass


def most_common_char(s):
    """Return the character that appears most often (assume one clear winner)."""
    pass


def is_unique(s):
    """CtCI 1.1 'Is Unique': True if no character appears twice. Use a set.
    is_unique("abc") -> True    is_unique("abca") -> False"""
    pass


def is_permutation(a, b):
    """CtCI 1.2 'Check Permutation': True if b is a rearrangement of a
    (same characters, same counts).  "dog","god" -> True    "aab","abb" -> False
    Hint: compare character counts."""
    pass


def word_lengths(words):
    """Return a dict mapping each word to its length.
    word_lengths(["hi", "yes"]) -> {"hi": 2, "yes": 3}
    Bonus: do it in one line with a dict comprehension  {w: len(w) for w in words}"""
    pass


def group_by_length(words):
    """Return a dict mapping length -> list of words with that length (in order).
    group_by_length(["a", "bb", "c"]) -> {1: ["a", "c"], 2: ["bb"]}"""
    pass


def common_items(a, b):
    """Return a SORTED list of the items that appear in both lists (no repeats)."""
    pass


def two_sum(nums, target):
    """The #1 most famous interview question.
    Return the indexes [i, j] (i < j) of the two numbers that add up to target.
    Assume exactly one answer exists.   two_sum([2, 7, 11, 15], 9) -> [0, 1]
    Hint: walk the list once; keep a dict of {number: index} you've seen.
    For each number, check if  target - number  is already in the dict."""
    pass


def first_unique_char(s):
    """Return the index of the first character that appears exactly once, or -1.
    first_unique_char("leetcode") -> 0     first_unique_char("aabb") -> -1"""
    pass
