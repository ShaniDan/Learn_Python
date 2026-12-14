from _helpers import call_raw, ensure, expect, need, test


def check_find_max(m):
    f = need(m, "find_max")
    for nums in [[3, 9, 2], [-5, -2, -9], [7]]:
        test(f, nums, want=max(nums))


def check_count_evens(m):
    f = need(m, "count_evens")
    test(f, [1, 2, 3, 4, 6], want=3)
    test(f, [], want=0)


def check_reverse_list(m):
    f = need(m, "reverse_list")
    test(f, [1, 2, 3], want=[3, 2, 1])
    test(f, [], want=[])
    original = [1, 2, 3]
    call_raw(f, original)
    ensure(original == [1, 2, 3], "reverse_list should return a NEW list and leave the original unchanged.")


def check_reverse_in_place(m):
    f = need(m, "reverse_in_place")
    for nums in [[1, 2, 3, 4], [1, 2, 3], [], [7]]:
        data = list(nums)
        call_raw(f, data)
        expect(data, nums[::-1], f"After reverse_in_place({nums!r}) the list")


def check_remove_duplicates(m):
    f = need(m, "remove_duplicates")
    test(f, [3, 1, 3, 2, 1], want=[3, 1, 2])
    test(f, [], want=[])


def check_squares_of_odds(m):
    f = need(m, "squares_of_odds")
    test(f, [1, 2, 3, 4, 5], want=[1, 9, 25])


def check_second_largest(m):
    f = need(m, "second_largest")
    test(f, [4, 1, 4, 3], want=3)
    test(f, [5, 5], want=None)
    test(f, [1, 2], want=1)
    test(f, [10], want=None)


def check_make_grid(m):
    f = need(m, "make_grid")
    test(f, 2, 3, 0, want=[[0, 0, 0], [0, 0, 0]])
    g = call_raw(f, 3, 2, 0)
    g[0][0] = 99
    ensure(g[1][0] == 0, "Changing one row changed another — your rows are the same list! "
                         "Use [[value] * cols for _ in range(rows)].")


def check_column(m):
    f = need(m, "column")
    test(f, [[1, 2], [3, 4], [5, 6]], 1, want=[2, 4, 6])
    test(f, [[1, 2], [3, 4], [5, 6]], 0, want=[1, 3, 5])


def check_merge_sorted(m):
    f = need(m, "merge_sorted")
    test(f, [1, 4, 9], [2, 3, 10], want=[1, 2, 3, 4, 9, 10])
    test(f, [], [1, 2], want=[1, 2])
    test(f, [5, 6], [], want=[5, 6])
    test(f, [1, 1, 2], [1, 3], want=[1, 1, 1, 2, 3])
