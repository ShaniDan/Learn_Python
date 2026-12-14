from _helpers import need, test


def check_add(m):
    f = need(m, "add")
    test(f, 2, 3, want=5)
    test(f, -1, 1, want=0)


def check_cube(m):
    f = need(m, "cube")
    test(f, 2, want=8)
    test(f, -3, want=-27)


def check_last_digit(m):
    f = need(m, "last_digit")
    test(f, 1234, want=4)
    test(f, 7, want=7)
    test(f, 90, want=0)


def check_full_name(m):
    f = need(m, "full_name")
    test(f, "Ada", "Lovelace", want="Ada Lovelace")


def check_shout(m):
    f = need(m, "shout")
    test(f, "hi", want="HI!")
    test(f, "Hello there", want="HELLO THERE!")


def check_is_even(m):
    f = need(m, "is_even")
    test(f, 4, want=True)
    test(f, 7, want=False)
    test(f, 0, want=True)


def check_celsius_to_fahrenheit(m):
    f = need(m, "celsius_to_fahrenheit")
    test(f, 100, want=212.0)
    test(f, 0, want=32.0)
    test(f, -40, want=-40.0)


def check_reverse(m):
    f = need(m, "reverse")
    test(f, "abc", want="cba")
    test(f, "", want="")


def check_power(m):
    f = need(m, "power")
    test(f, 3, want=9)
    test(f, 2, 5, want=32)
