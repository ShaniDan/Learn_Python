from _helpers import call_raw, expect, need, test


def check_is_unique(m):
    f = need(m, "is_unique")
    for s, want in [("abcdef", True), ("abcdea", False), ("", True), ("a", True), ("aA", True), ("  ", False)]:
        test(f, s, want=want)


def check_check_permutation(m):
    f = need(m, "check_permutation")
    for a, b, want in [("abc", "bca", True), ("abc", "abd", False), ("aabb", "abab", True),
                       ("aab", "abb", False), ("abc", "abcd", False), ("Abc", "abc", False), ("", "", True)]:
        test(f, a, b, want=want)


def check_urlify(m):
    f = need(m, "urlify")
    test(f, "Mr John Smith    ", 13, want="Mr%20John%20Smith")
    test(f, "nospace", 7, want="nospace")
    test(f, " a  ", 2, want="%20a")


def check_palindrome_permutation(m):
    f = need(m, "palindrome_permutation")
    for s, want in [("Tact Coa", True), ("aab", True), ("abc", False), ("", True), ("a", True),
                    ("aabbccd", True), ("aabbcd", False), ("Race car", True)]:
        test(f, s, want=want)


def check_one_away(m):
    f = need(m, "one_away")
    for a, b, want in [("pale", "ple", True), ("pales", "pale", True), ("pale", "bale", True),
                       ("pale", "bake", False), ("pale", "pale", True), ("", "a", True),
                       ("a", "abc", False), ("abc", "acb", False), ("ple", "pale", True)]:
        test(f, a, b, want=want)


def check_string_compression(m):
    f = need(m, "string_compression")
    for s, want in [("aabcccccaaa", "a2b1c5a3"), ("abc", "abc"), ("", ""), ("aaaa", "a4"),
                    ("aabb", "aabb"), ("AAAaaa", "A3a3")]:
        test(f, s, want=want)


def check_rotate_matrix(m):
    f = need(m, "rotate_matrix")
    cases = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
        ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
        ([[1]], [[1]]),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
         [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]]),
    ]
    for before, after in cases:
        mat = [row[:] for row in before]
        call_raw(f, mat)
        expect(mat, after, f"After rotate_matrix({before!r}) the matrix")


def check_zero_matrix(m):
    f = need(m, "zero_matrix")
    cases = [
        ([[1, 2, 3], [4, 0, 6], [7, 8, 9]], [[1, 0, 3], [0, 0, 0], [7, 0, 9]]),
        ([[0, 1, 2], [3, 4, 5]], [[0, 0, 0], [0, 4, 5]]),
        ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),
        ([[1, 0, 1, 1], [1, 1, 1, 0], [1, 1, 1, 1]], [[0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 1, 0]]),
    ]
    for before, after in cases:
        mat = [row[:] for row in before]
        call_raw(f, mat)
        expect(mat, after, f"After zero_matrix({before!r}) the matrix")


def check_string_rotation(m):
    f = need(m, "string_rotation")
    for a, b, want in [("waterbottle", "erbottlewat", True), ("waterbottle", "erbottlewta", False),
                       ("abc", "abcd", False), ("aa", "aa", True), ("", "", True), ("ab", "ba", True)]:
        test(f, a, b, want=want)
