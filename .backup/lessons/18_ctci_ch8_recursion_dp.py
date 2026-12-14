# =============================================================================
#  LESSON 18 — CtCI Chapter 8: Recursion and Dynamic Programming
# =============================================================================
#  📖 READ FIRST:   Chapter 8 intro + questions   PDF page 142
#  ✅ SOLUTIONS:    PDF page 354
#
#  RECURSION = a function that calls itself on a SMALLER version of the
#  problem. Every recursive function needs:
#     1. a BASE CASE — a tiny input you can answer directly (stops the calls)
#     2. a RECURSIVE CASE — solve using the answer to a smaller input
# =============================================================================

from functools import lru_cache


# --- 1. The classic -----------------------------------------------------------------------------

def factorial(n):
    if n <= 1:                  # base case
        return 1
    return n * factorial(n - 1) # recursive case: n! = n * (n-1)!

print(factorial(5))             # 120
#  How it runs:  factorial(5) = 5 * factorial(4)
#                             = 5 * 4 * factorial(3) = ... = 5*4*3*2*1
#  Forget the base case → RecursionError (Python's limit is ~1000 calls deep).


# --- 2. Fibonacci: why naive recursion can be terrible (book PDF page 143) -----------------

def fib_slow(n):
    if n < 2:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)    # 2 calls per level → O(2ⁿ)!

#  fib_slow(35) takes seconds; fib_slow(50) would take hours. It recomputes
#  the same values over and over (fib(3) is computed thousands of times).


# --- 3. DYNAMIC PROGRAMMING = recursion + remembering answers ------------------------------

# 3a. Top-down with MEMOIZATION — save each answer in a dict the first time.
def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]

# 3b. Python shortcut: @lru_cache memoizes any function automatically.
@lru_cache(maxsize=None)
def fib_cached(n):
    return n if n < 2 else fib_cached(n - 1) + fib_cached(n - 2)

# 3c. Bottom-up — build answers from the smallest up, in a loop.
def fib_bottom_up(n):
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b

print(fib_memo(80), fib_cached(80), fib_bottom_up(80))   # instant — O(n)


# --- 4. Backtracking: build all possibilities ---------------------------------------------
#  Make a choice, recurse, undo the choice, try the next one.

def all_binary_strings(n, prefix=""):
    if len(prefix) == n:
        return [prefix]
    return all_binary_strings(n, prefix + "0") + all_binary_strings(n, prefix + "1")

print(all_binary_strings(2))        # ['00', '01', '10', '11']


# --- 5. How to approach a recursive problem (book PDF page 142) ---------------------------
#  Ask: "If I already had the answer for n-1 (or a smaller piece), how would
#  I get the answer for n?" Then write the base case. Then add memoization
#  if the same sub-problems repeat.


# =============================================================================
#  EXERCISES — the checker uses big inputs with time limits, so some of
#  these NEED memoization.
# =============================================================================

def sum_list(nums):
    """Warm-up: add up a list RECURSIVELY (no loops, no sum()).
    Base case: empty list → 0. Otherwise: first item + sum of the rest."""
    pass


def fib(n):
    """Return the nth Fibonacci number (fib(0)=0, fib(1)=1). Must handle
    fib(90) instantly — use memoization or bottom-up."""
    pass


def triple_step(n):
    """8.1 Triple Step — a child climbs n stairs taking 1, 2 or 3 steps at a
    time. How many different ways are there?
    triple_step(3) -> 4   (1+1+1, 1+2, 2+1, 3).   triple_step(0) -> 1
    Must handle n = 50 quickly."""
    pass


def robot_paths(grid):
    """8.2 Robot in a Grid (counting version) — a robot starts top-left and
    can only move RIGHT or DOWN. Cells with 1 are blocked, 0 are open.
    Return the number of different paths to the bottom-right cell (0 if
    none). The book asks for one path; counting is a nice DP twist.
    robot_paths([[0, 0], [0, 0]]) -> 2"""
    pass


def magic_index(arr):
    """8.3 Magic Index — arr is sorted with DISTINCT integers. A magic index
    is i where arr[i] == i. Return one, or -1. Beat O(n) using a
    binary-search style recursion: if arr[mid] < mid, the answer can only be
    to the right."""
    pass


def power_set(items):
    """8.4 Power Set — return all subsets of items as a list of lists (any
    order). power_set([1, 2]) -> [[], [1], [2], [1, 2]]
    Idea: subsets of [1, 2, 3] = subsets of [2, 3], plus each of those with 1 added."""
    pass


def recursive_multiply(a, b):
    """8.5 Recursive Multiply — multiply two positive ints WITHOUT using *.
    You may use +, -, and bit shifts. Aim for fewer than b additions:
    a*b = 2 * (a * (b//2)) [+ a if b is odd], and doubling is  x + x  or  x << 1."""
    pass


def permutations(s):
    """8.7 Permutations without Dups — all orderings of a string whose
    characters are unique. Return a list of strings (any order).
    permutations("abc") -> ["abc", "acb", "bac", "bca", "cab", "cba"]"""
    pass


def permutations_with_dups(s):
    """8.8 Permutations with Dups — all DISTINCT orderings; s may repeat
    letters. permutations_with_dups("aab") -> ["aab", "aba", "baa"]
    (Generating everything then dropping duplicates works, but the book
    shows a better way: count each letter and build from the counts.)"""
    pass


def parens(n):
    """8.9 Parens — all valid combinations of n pairs of parentheses.
    parens(3) -> ["((()))", "(()())", "(())()", "()(())", "()()()"]  (any order)
    Backtracking: add "(" if you still have some left; add ")" only if
    there are more "(" than ")" so far."""
    pass


def coins(n):
    """8.11 Coins — number of ways to make n cents with quarters (25),
    dimes (10), nickels (5) and pennies (1). Order doesn't matter.
    coins(10) -> 4    (10, 5+5, 5+1*5, 1*10).    Must handle n = 1000 quickly."""
    pass


def tower_of_hanoi(n):
    """8.6 Towers of Hanoi — move n disks from tower "A" to tower "C" using
    "B". Return the list of moves as (from, to) tuples.
    tower_of_hanoi(1) -> [("A", "C")]
    Recursive idea: move n-1 disks A→B, move the biggest A→C, move n-1 B→C."""
    pass
