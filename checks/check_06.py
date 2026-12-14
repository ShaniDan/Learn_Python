from _helpers import need, test, time_limit


def check_sum_to(m):
    f = need(m, "sum_to")
    for n in [0, 1, 4, 100]:
        test(f, n, want=n * (n + 1) // 2)


def check_factorial(m):
    f = need(m, "factorial")
    for n, want in [(0, 1), (1, 1), (5, 120), (10, 3628800)]:
        test(f, n, want=want)


def check_count_vowels(m):
    f = need(m, "count_vowels")
    test(f, "Hello World", want=3)
    test(f, "AEIOU aeiou", want=10)
    test(f, "rhythm", want=0)


def check_reverse_string(m):
    f = need(m, "reverse_string")
    test(f, "abc", want="cba")
    test(f, "", want="")
    test(f, "racecar", want="racecar")


def check_count_digits(m):
    f = need(m, "count_digits")
    for n in [9, 10, 12345, 1000000]:
        test(f, n, want=len(str(n)))


def check_sum_of_digits(m):
    f = need(m, "sum_of_digits")
    test(f, 1234, want=10)
    test(f, 5, want=5)
    test(f, 909, want=18)


def check_is_prime(m):
    f = need(m, "is_prime")
    primes = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 97}
    with time_limit(5, "is_prime"):
        for n in list(range(0, 32)) + [97, 100]:
            test(f, n, want=n in primes)


def check_is_palindrome(m):
    f = need(m, "is_palindrome")
    for s, want in [("racecar", True), ("abba", True), ("abca", False), ("a", True), ("", True), ("ab", False)]:
        test(f, s, want=want)


def check_first_repeated_char(m):
    f = need(m, "first_repeated_char")
    test(f, "abcbd", want="b")
    test(f, "abcab", want="a")
    test(f, "abc", want=None)
    test(f, "", want=None)
