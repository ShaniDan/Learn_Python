from _helpers import need, test, time_limit


def check_char_counts(m):
    f = need(m, "char_counts")
    test(f, "hello", want={"h": 1, "e": 1, "l": 2, "o": 1})
    test(f, "", want={})


def check_most_common_char(m):
    f = need(m, "most_common_char")
    test(f, "banana", want="a")
    test(f, "mississippii", want="i")


def check_is_unique(m):
    f = need(m, "is_unique")
    for s, want in [("abc", True), ("abca", False), ("", True), ("Aa", True), ("hello", False)]:
        test(f, s, want=want)


def check_is_permutation(m):
    f = need(m, "is_permutation")
    for a, b, want in [("dog", "god", True), ("aab", "abb", False), ("abc", "ab", False),
                       ("listen", "silent", True), ("", "", True)]:
        test(f, a, b, want=want)


def check_word_lengths(m):
    f = need(m, "word_lengths")
    test(f, ["hi", "yes"], want={"hi": 2, "yes": 3})


def check_group_by_length(m):
    f = need(m, "group_by_length")
    test(f, ["a", "bb", "c"], want={1: ["a", "c"], 2: ["bb"]})
    test(f, [], want={})


def check_common_items(m):
    f = need(m, "common_items")
    test(f, [3, 1, 2, 2], [2, 3, 4, 3], want=[2, 3])
    test(f, [1], [2], want=[])


def check_two_sum(m):
    f = need(m, "two_sum")
    test(f, [2, 7, 11, 15], 9, want=[0, 1])
    test(f, [3, 2, 4], 6, want=[1, 2])
    test(f, [3, 3], 6, want=[0, 1])
    big = list(range(1, 200_001))
    with time_limit(2, "two_sum on 200,000 numbers"):
        test(f, big, 399_999, want=[199_998, 199_999])


def check_first_unique_char(m):
    f = need(m, "first_unique_char")
    test(f, "leetcode", want=0)
    test(f, "loveleetcode", want=2)
    test(f, "aabb", want=-1)
