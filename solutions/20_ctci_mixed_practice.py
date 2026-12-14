# Solutions for lesson 20 (CtCI Chapters 16 & 17). Compare with the book on PDF pages 474 and 542.
import heapq
from collections import OrderedDict


def number_swapper(a, b):
    a = a - b      # a now holds the difference
    b = a + b      # (a - b) + b = original a
    a = b - a      # original a - (a - b) = original b
    return (a, b)


def factorial_zeros(n):
    count = 0
    power = 5
    while power <= n:
        count += n // power     # multiples of 5, 25, 125... each add a factor of 5
        power *= 5
    return count


def smallest_difference(a, b):
    a, b = sorted(a), sorted(b)
    i = j = 0
    best = float("inf")
    while i < len(a) and j < len(b):
        best = min(best, abs(a[i] - b[j]))
        if a[i] < b[j]:
            i += 1
        else:
            j += 1
    return best


def max_subarray_sum(nums):
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


def pairs_with_sum(nums, target):
    seen = set()
    pairs = set()
    for x in nums:
        if target - x in seen:
            pairs.add((min(x, target - x), max(x, target - x)))
        seen.add(x)
    return sorted(pairs)


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


def majority_element(nums):
    candidate, count = None, 0
    for x in nums:                     # Boyer–Moore voting
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate if nums.count(candidate) * 2 > len(nums) else -1


def smallest_k(nums, k):
    return heapq.nsmallest(k, nums)


def masseuse(appointments):
    take, skip = 0, 0                  # best totals if we take / skip the previous one
    for minutes in appointments:
        take, skip = skip + minutes, max(take, skip)
    return max(take, skip)


def histogram_volume(heights):
    n = len(heights)
    left_max = [0] * n
    right_max = [0] * n
    tallest = 0
    for i in range(n):
        tallest = max(tallest, heights[i])
        left_max[i] = tallest
    tallest = 0
    for i in range(n - 1, -1, -1):
        tallest = max(tallest, heights[i])
        right_max[i] = tallest
    return sum(min(left_max[i], right_max[i]) - heights[i] for i in range(n))


def living_people(people):
    delta = [0] * 102                  # years 1900..2001
    for birth, death in people:
        delta[birth - 1900] += 1
        delta[death - 1900 + 1] -= 1
    best_year, best, alive = 1900, -1, 0
    for i in range(101):
        alive += delta[i]
        if alive > best:
            best, best_year = alive, 1900 + i
    return best_year
