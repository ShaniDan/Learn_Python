# Solutions for lesson 05.

def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    return "zero"


def max_of_three(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def ticket_price(age):
    if age < 3:
        return 0
    elif age <= 12:
        return 5
    elif age <= 64:
        return 12
    return 7


def is_vowel(ch):
    return ch.lower() in "aeiou"


def same_length(a, b):
    return len(a) == len(b)
