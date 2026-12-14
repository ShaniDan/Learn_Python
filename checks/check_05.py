from _helpers import need, test


def check_sign(m):
    f = need(m, "sign")
    test(f, 5, want="positive")
    test(f, -2, want="negative")
    test(f, 0, want="zero")


def check_max_of_three(m):
    f = need(m, "max_of_three")
    for args in [(1, 2, 3), (3, 2, 1), (2, 3, 1), (5, 5, 1), (-1, -5, -3)]:
        test(f, *args, want=max(args))


def check_is_leap_year(m):
    f = need(m, "is_leap_year")
    for y, want in [(2024, True), (2023, False), (1900, False), (2000, True), (2100, False)]:
        test(f, y, want=want)


def check_fizzbuzz(m):
    f = need(m, "fizzbuzz")
    for n, want in [(15, "FizzBuzz"), (30, "FizzBuzz"), (9, "Fizz"), (10, "Buzz"), (7, "7"), (1, "1")]:
        test(f, n, want=want)


def check_ticket_price(m):
    f = need(m, "ticket_price")
    for a, want in [(0, 0), (2, 0), (3, 5), (12, 5), (13, 12), (64, 12), (65, 7), (90, 7)]:
        test(f, a, want=want)


def check_is_vowel(m):
    f = need(m, "is_vowel")
    for ch in "aeiouAEIOU":
        test(f, ch, want=True)
    for ch in "bzY":
        test(f, ch, want=False)


def check_same_length(m):
    f = need(m, "same_length")
    test(f, "abc", "cab", want=True)
    test(f, "abc", "ab", want=False)
