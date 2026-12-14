from _helpers import need, test


def check_swap_pair(m):
    f = need(m, "swap_pair")
    test(f, (1, 2), want=(2, 1))


def check_min_max(m):
    f = need(m, "min_max")
    test(f, [4, 1, 9], want=(1, 9))
    test(f, [5], want=(5, 5))


def check_sort_by_length(m):
    f = need(m, "sort_by_length")
    test(f, ["ccc", "a", "bb"], want=["a", "bb", "ccc"])
    test(f, ["xx", "a", "yy", "b"], want=["a", "b", "xx", "yy"])


def check_sort_students(m):
    f = need(m, "sort_students")
    test(f, [("Bo", 90), ("Ann", 90), ("Cy", 95)], want=[("Cy", 95), ("Ann", 90), ("Bo", 90)])


def check_are_anagrams(m):
    f = need(m, "are_anagrams")
    test(f, "Listen", "Silent", want=True)
    test(f, "abc", "abd", want=False)
    test(f, "aab", "ab", want=False)


def check_pair_up(m):
    f = need(m, "pair_up")
    test(f, ["a", "b"], [1, 2], want={"a": 1, "b": 2})


def check_manhattan_distance(m):
    f = need(m, "manhattan_distance")
    test(f, (0, 0), (3, 4), want=7)
    test(f, (5, -1), (2, 3), want=7)


def check_all_positive(m):
    f = need(m, "all_positive")
    test(f, [1, 2, 3], want=True)
    test(f, [1, 0, 3], want=False)
    test(f, [], want=True)


def check_neighbors(m):
    f = need(m, "neighbors")
    test(f, (0, 0), 3, 3, want=[(1, 0), (0, 1)])
    test(f, (1, 1), 3, 3, want=[(0, 1), (2, 1), (1, 0), (1, 2)])
    test(f, (2, 2), 3, 3, want=[(1, 2), (2, 1)])
