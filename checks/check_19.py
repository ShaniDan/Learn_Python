import random

import _helpers as H
from _helpers import call_raw, ensure, expect, need, test, time_limit


def _sort_check(f, name):
    random.seed(7)
    cases = [[], [1], [3, 1, 2], [5, 5, 1, 5], [9, -2, 0, 4, 4, 8, -7]]
    cases.append([random.randint(-1000, 1000) for _ in range(500)])
    for nums in cases:
        original = list(nums)
        H.CURRENT_CALL = f"{name}({H.show(nums)})"
        got = f(nums)
        expect(got, sorted(original), H.CURRENT_CALL)
    with time_limit(3, f"{name} on 50,000 numbers (is it really O(n log n)?)"):
        big = [random.randint(0, 10**6) for _ in range(50_000)]
        expect(f(list(big)), sorted(big), f"{name} on 50,000 random numbers")


def check_merge_sort(m):
    _sort_check(need(m, "merge_sort"), "merge_sort")


def check_quick_sort(m):
    _sort_check(need(m, "quick_sort"), "quick_sort")


def check_binary_search(m):
    f = need(m, "binary_search")
    nums = [1, 3, 5, 7, 9, 11]
    for t, want in [(7, 3), (1, 0), (11, 5), (4, -1), (0, -1), (12, -1)]:
        test(f, nums, t, want=want)
    test(f, [], 3, want=-1)
    big = list(range(0, 2_000_000, 2))
    with time_limit(1, "binary_search on 1,000,000 numbers, 1000 times"):
        for t in range(0, 2000, 2):
            if f(big, t) != t // 2:
                raise H.Fail(f"binary_search(big list, {t}) is wrong")


def check_sorted_merge(m):
    f = need(m, "sorted_merge")
    for a_real, b in [([1, 4, 7], [2, 9]), ([], [1, 2]), ([1, 2], []), ([5, 6], [1, 2]), ([1, 3, 5], [2, 4, 6])]:
        a = a_real + [None] * len(b)
        call_raw(f, a, list(b))
        expect(a, sorted(a_real + b), f"After sorted_merge({a_real + [None] * len(b)}, {b}) the list a")


def check_group_anagrams(m):
    f = need(m, "group_anagrams")
    words = ["cat", "dog", "tac", "god", "act", "zzz"]
    H.CURRENT_CALL = f"group_anagrams({words})"
    got = H.call(f, words)
    ensure(isinstance(got, list) and sorted(got) == sorted(words),
           f"{H.CURRENT_CALL} must return all the same words, reordered. Got {got!r}")
    keys = ["".join(sorted(w)) for w in got]
    seen = set()
    for i, k in enumerate(keys):
        if k in seen and keys[i - 1] != k:
            raise H.Fail(f"{H.CURRENT_CALL} returned {got}: the anagrams of {got[i]!r} aren't all together.")
        seen.add(k)


def check_search_rotated(m):
    f = need(m, "search_rotated")
    nums = [15, 16, 19, 20, 25, 1, 3, 4, 5, 7, 10, 14]
    for t in nums + [2, 30, 0]:
        test(f, nums, t, want=nums.index(t) if t in nums else -1)
    test(f, [1, 2, 3, 4], 3, want=2)
    test(f, [4, 1], 1, want=1)
    test(f, [], 1, want=-1)


def check_sorted_matrix_search(m):
    f = need(m, "sorted_matrix_search")
    mat = [[15, 20, 40, 85], [20, 35, 80, 95], [30, 55, 95, 105], [40, 80, 100, 120]]
    test(f, mat, 55, want=(2, 1))
    test(f, mat, 120, want=(3, 3))
    test(f, mat, 15, want=(0, 0))
    test(f, mat, 56, want=None)


def check_peaks_and_valleys(m):
    f = need(m, "peaks_and_valleys")
    for nums in [[5, 3, 1, 2, 3], [1, 2, 3, 4, 5, 6], [9, 1, 0, 4, 8, 7], [1], []]:
        data = list(nums)
        call_raw(f, data)
        ensure(sorted(data) == sorted(nums), f"peaks_and_valleys({nums}) changed the values: {data}")
        for i in range(1, len(data)):
            ok = data[i - 1] >= data[i] if i % 2 == 1 else data[i - 1] <= data[i]
            ensure(ok, f"peaks_and_valleys({nums}) gave {data}: should alternate  >= <= >= <= ...")


def check_first_bad_version(m):
    f = need(m, "first_bad_version")
    for n, first in [(10, 4), (1, 1), (1000, 1000), (1_000_000, 123_457), (5, 1)]:
        calls = [0]

        def is_bad(v, first=first, calls=calls):
            calls[0] += 1
            return v >= first

        H.CURRENT_CALL = f"first_bad_version({n}, is_bad)  (first bad is {first})"
        expect(f(n, is_bad), first, H.CURRENT_CALL)
        limit = n.bit_length() + 2
        ensure(calls[0] <= limit, f"{H.CURRENT_CALL} called is_bad {calls[0]} times; binary search needs ≤ {limit}.")
