import re

from _helpers import Fail, need, test, time_limit


def _norm(s):
    s = str(s).lower().replace(" ", "").replace("²", "^2").replace("**", "^").replace("ⁿ", "^n")
    s = s.replace("o(n*n)", "o(n^2)").replace("o(logn)", "o(log(n))").replace("o(nlogn)", "o(nlog(n))")
    s = s.replace("o(n*logn)", "o(nlog(n))").replace("o(n*log(n))", "o(nlog(n))")
    s = s.replace("o(ab)", "o(a*b)").replace("o(b+a)", "o(a+b)").replace("o(b*a)", "o(a*b)")
    return s


def _answer(m, name, accepted, explain):
    v = need(m, name)
    if _norm(v) not in {_norm(a) for a in accepted}:
        raise Fail(f"{name} = {v!r} isn't right.\n   {explain}")


def check_answer_1(m):
    _answer(m, "answer_1", ["O(n)"], "Two loops one AFTER the other = O(n + n) = O(2n). Drop the constant.")


def check_answer_2(m):
    _answer(m, "answer_2", ["O(n^2)"], "A loop INSIDE a loop over the same input multiplies: n * n.")


def check_answer_3(m):
    _answer(m, "answer_3", ["O(a * b)"], "Two different inputs, nested → multiply, and use both letters.")


def check_answer_4(m):
    _answer(m, "answer_4", ["O(log n)"], "n is halved each step — how many halvings until it reaches 1?")


def check_answer_5(m):
    _answer(m, "answer_5", ["O(n log n)"], "sorted() dominates — Python's sort is O(n log n).")


def check_answer_6(m):
    _answer(m, "answer_6", ["O(2^n)"], "Each call makes 2 more calls, n levels deep: branches^depth.")


def check_answer_7(m):
    _answer(m, "answer_7", ["O(n^2)"], "`x in a_list` is a hidden O(n) loop, done n times.")


def check_answer_8(m):
    _answer(m, "answer_8", ["O(k)"], "Each dict lookup is O(1), done once per key.")


def check_has_duplicate(m):
    f = need(m, "has_duplicate")
    test(f, [1, 2, 3, 2], want=True)
    test(f, [1, 2, 3], want=False)
    test(f, [], want=False)
    with time_limit(2, "has_duplicate on 300,000 numbers"):
        test(f, list(range(300_000)), want=False)


def check_count_common(m):
    f = need(m, "count_common")
    test(f, [1, 2, 2, 3], [2, 3, 3, 4], want=2)
    test(f, [], [1], want=0)
    with time_limit(2, "count_common on 200,000 numbers each"):
        test(f, list(range(200_000)), list(range(100_000, 300_000)), want=100_000)


def check_pair_sum_sorted(m):
    f = need(m, "pair_sum_sorted")
    test(f, [1, 2, 4, 7, 11], 15, want=True)
    test(f, [1, 2, 4, 7, 11], 10, want=False)
    test(f, [5], 10, want=False)
    test(f, [5, 5], 10, want=True)
    with time_limit(2, "pair_sum_sorted on 500,000 numbers"):
        test(f, list(range(0, 1_000_000, 2)), 3, want=False)


def check_build_string(m):
    f = need(m, "build_string")
    test(f, 4, want="0,1,2,3")
    test(f, 1, want="0")
    with time_limit(3, "build_string(1_000_000)"):
        s = f(1_000_000)
    if not (isinstance(s, str) and s.endswith(",999999") and s.count(",") == 999_999):
        raise Fail("build_string(1_000_000) returned the wrong string.")
