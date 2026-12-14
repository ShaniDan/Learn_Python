# Solutions for lesson 06.

def sum_to(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def count_vowels(s):
    count = 0
    for ch in s:
        if ch.lower() in "aeiou":
            count += 1
    return count


def reverse_string(s):
    out = ""
    for ch in s:
        out = ch + out
    return out


def count_digits(n):
    digits = 0
    while n > 0:
        n //= 10
        digits += 1
    return digits


def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:          # only need to test up to the square root
        if n % d == 0:
            return False
        d += 1
    return True


def is_palindrome(s):
    for i in range(len(s) // 2):
        if s[i] != s[-1 - i]:
            return False
    return True


def first_repeated_char(s):
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[i] == s[j]:
                return s[i]
    return None
