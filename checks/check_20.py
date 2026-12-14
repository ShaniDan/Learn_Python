import random

import _helpers as H
from _helpers import ensure, expect, need, test, time_limit


def check_number_swapper(m):
    f = need(m, "number_swapper")
    for a, b in [(3, 9), (-4, 7), (5, 5), (0, 12)]:
        test(f, a, b, want=(b, a))


def check_factorial_zeros(m):
    f = need(m, "factorial_zeros")
    for n, want in [(0, 0), (4, 0), (5, 1), (10, 2), (25, 6), (100, 24)]:
        test(f, n, want=want)
    with time_limit(1, "factorial_zeros(10**15)"):
        test(f, 10**15, want=249999999999997)


def check_smallest_difference(m):
    f = need(m, "smallest_difference")
    test(f, [1, 3, 15, 11, 2], [23, 127, 235, 19, 8], want=3)
    test(f, [1, 2], [2, 9], want=0)
    random.seed(3)
    a = random.sample(range(0, 10**9, 7), 100_000)
    b = random.sample(range(3, 10**9, 7), 100_000)
    with time_limit(3, "smallest_difference on 100,000 numbers each"):
        got = f(a, b)
    sa, sb = sorted(a), sorted(b)
    i = j = 0
    best = float("inf")
    while i < len(sa) and j < len(sb):
        best = min(best, abs(sa[i] - sb[j]))
        if sa[i] < sb[j]:
            i += 1
        else:
            j += 1
    expect(got, best, "smallest_difference on two lists of 100,000 random numbers")


def check_max_subarray_sum(m):
    f = need(m, "max_subarray_sum")
    for nums, want in [([2, -8, 3, -2, 4, -10], 5), ([-3, -1, -2], -1), ([5], 5), ([1, 2, 3], 6),
                       ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6)]:
        test(f, nums, want=want)
    with time_limit(2, "max_subarray_sum on 1,000,000 numbers"):
        test(f, [1, -1] * 500_000, want=1)


def check_pairs_with_sum(m):
    f = need(m, "pairs_with_sum")
    test(f, [1, 5, 7, -1, 5], 6, want=[(-1, 7), (1, 5)])
    test(f, [3, 3, 3], 6, want=[(3, 3)])
    test(f, [3], 6, want=[])
    test(f, [2, 4, 3, 3, 1, 5], 6, want=[(1, 5), (2, 4), (3, 3)])


def check_LRUCache(m):
    C = need(m, "LRUCache")
    H.CURRENT_CALL = "LRUCache(2) operations"
    c = C(2)
    c.put("a", 1)
    c.put("b", 2)
    expect(c.get("a"), 1, "put(a,1); put(b,2); get(a)")
    c.put("c", 3)                         # evicts b (a was used more recently)
    expect(c.get("b"), None, "after put(c,3), get(b) — b was least recently used and should be gone")
    expect(c.get("a"), 1, "get(a)")
    expect(c.get("c"), 3, "get(c)")
    c.put("a", 10)                        # update, a is newest
    c.put("d", 4)                         # evicts c
    expect(c.get("c"), None, "after put(a,10); put(d,4), get(c) should be evicted")
    expect(c.get("a"), 10, "get(a) after updating it to 10")
    expect(c.get("d"), 4, "get(d)")


def check_missing_number(m):
    f = need(m, "missing_number")
    test(f, [3, 0, 1], want=2)
    test(f, [0], want=1)
    test(f, [1], want=0)
    nums = list(range(100_001))
    nums.remove(54_321)
    random.seed(1)
    random.shuffle(nums)
    with time_limit(2, "missing_number on 100,000 numbers"):
        test(f, nums, want=54_321)


def check_majority_element(m):
    f = need(m, "majority_element")
    for nums, want in [([1, 2, 5, 9, 5, 9, 5, 5, 5], 5), ([3, 1, 7, 1, 3, 7, 3, 7, 1, 7, 7], -1),
                       ([4], 4), ([1, 2], -1), ([2, 2, 1], 2)]:
        test(f, nums, want=want)


def check_smallest_k(m):
    f = need(m, "smallest_k")
    test(f, [5, 1, 8, 3, 9, 2], 3, want=[1, 2, 3])
    test(f, [4, 4, 1], 2, want=[1, 4])
    test(f, [7], 0, want=[])


def check_masseuse(m):
    f = need(m, "masseuse")
    for appts, want in [([30, 15, 60, 75, 45, 15, 15, 45], 180), ([75, 105, 120, 75, 90, 135], 330),
                        ([], 0), ([10], 10), ([10, 20], 20)]:
        test(f, appts, want=want)
    with time_limit(2, "masseuse on 100,000 appointments"):
        test(f, [15] * 100_000, want=15 * 50_000)


def check_histogram_volume(m):
    f = need(m, "histogram_volume")
    test(f, [0, 0, 4, 0, 0, 6, 0, 0, 3, 0, 5, 0, 1, 0, 0, 0], want=26)
    test(f, [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], want=6)
    test(f, [], want=0)
    test(f, [3, 2, 1], want=0)


def check_living_people(m):
    f = need(m, "living_people")
    people = [(1900, 1950), (1940, 1990), (1945, 1960), (1955, 2000), (1970, 1980)]
    test(f, people, want=1945)
    test(f, [(1990, 1995), (1910, 1915)], want=1910)
    test(f, [(1950, 1960), (1960, 1970)], want=1960)
