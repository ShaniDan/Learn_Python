# Solutions for lesson 18 (CtCI Chapter 8). Compare with the book on PDF page 354.
from functools import lru_cache


def sum_list(nums):
    if not nums:
        return 0
    return nums[0] + sum_list(nums[1:])


def fib(n, memo={}):          # (a mutable default used ON PURPOSE as a shared cache)
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]


def triple_step(n):
    @lru_cache(maxsize=None)
    def ways(k):
        if k < 0:
            return 0
        if k == 0:
            return 1
        return ways(k - 1) + ways(k - 2) + ways(k - 3)
    return ways(n)


def robot_paths(grid):
    rows, cols = len(grid), len(grid[0])
    paths = [[0] * cols for _ in range(rows)]      # bottom-up DP table
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                paths[r][c] = 0
            elif r == 0 and c == 0:
                paths[r][c] = 1
            else:
                from_top = paths[r - 1][c] if r > 0 else 0
                from_left = paths[r][c - 1] if c > 0 else 0
                paths[r][c] = from_top + from_left
    return paths[-1][-1]


def magic_index(arr, lo=0, hi=None):
    if hi is None:
        hi = len(arr) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == mid:
        return mid
    if arr[mid] < mid:
        return magic_index(arr, mid + 1, hi)
    return magic_index(arr, lo, mid - 1)


def power_set(items):
    if not items:
        return [[]]
    rest = power_set(items[1:])
    return rest + [[items[0]] + subset for subset in rest]


def recursive_multiply(a, b):
    if b == 0:
        return 0
    if b == 1:
        return a
    half = recursive_multiply(a, b >> 1)
    doubled = half + half
    return doubled + a if b & 1 else doubled


def permutations(s):
    if len(s) <= 1:
        return [s]
    result = []
    for i, ch in enumerate(s):
        for rest in permutations(s[:i] + s[i + 1:]):
            result.append(ch + rest)
    return result


def permutations_with_dups(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    result = []

    def build(prefix, remaining):
        if remaining == 0:
            result.append(prefix)
            return
        for ch in counts:
            if counts[ch] > 0:
                counts[ch] -= 1
                build(prefix + ch, remaining - 1)
                counts[ch] += 1          # undo the choice (backtrack)

    build("", len(s))
    return result


def parens(n):
    result = []

    def build(current, open_left, close_left):
        if open_left == 0 and close_left == 0:
            result.append(current)
            return
        if open_left > 0:
            build(current + "(", open_left - 1, close_left)
        if close_left > open_left:
            build(current + ")", open_left, close_left - 1)

    build("", n, n)
    return result


def coins(n):
    denoms = [25, 10, 5, 1]

    @lru_cache(maxsize=None)
    def ways(amount, index):
        if index == len(denoms) - 1:
            return 1                       # only pennies left: exactly one way
        total = 0
        coin = denoms[index]
        for used in range(amount // coin + 1):
            total += ways(amount - used * coin, index + 1)
        return total

    return ways(n, 0)


def tower_of_hanoi(n, src="A", spare="B", dst="C"):
    if n == 0:
        return []
    return (tower_of_hanoi(n - 1, src, dst, spare)
            + [(src, dst)]
            + tower_of_hanoi(n - 1, spare, src, dst))
