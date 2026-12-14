# =============================================================================
#  LESSON 05 — Making decisions: if / elif / else
# =============================================================================


# --- 1. if ------------------------------------------------------------------------

temperature = 30
if temperature > 25:
    print("It's hot")           # runs only when the condition is True
print("This always runs")       # not indented → not part of the if


# --- 2. if / else -------------------------------------------------------------------

age = 16
if age >= 18:
    print("adult")
else:
    print("minor")


# --- 3. if / elif / else — checked top to bottom, FIRST match wins --------------

def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

print(grade(95), grade(85), grade(42))      # A B F


# --- 4. Comparison operators -------------------------------------------------------
#   ==  equal          !=  not equal
#   <   less           <=  less or equal
#   >   greater        >=  greater or equal
#  Python lets you chain them:   0 <= x < 10


# --- 5. Combining conditions: and / or / not -----------------------------------

x = 7
print(x > 0 and x < 10)     # True  — both must be True
print(x < 0 or x == 7)      # True  — at least one is True
print(not x == 7)           # False — flips True/False
print(0 <= x < 10)          # True  — chained comparison


# --- 6. "Truthy" and "falsy" ---------------------------------------------------------
#  These count as False in an if:  0, 0.0, "" (empty string), [], {}, None
#  Everything else counts as True.

name = ""
if not name:
    print("name is empty")


# --- 7. Returning a condition directly ----------------------------------------------
#  Beginners write:                 Pros write:
#      if n > 0:                        return n > 0
#          return True
#      else:
#          return False


# --- 8. Returning early (a "guard clause") ----------------------------------------
#  Handle the special case first and return — keeps the rest of the code flat.

def safe_divide(a, b):
    if b == 0:
        return None
    return a / b


# =============================================================================
#  EXERCISES
# =============================================================================

def sign(n):
    """Return "positive", "negative" or "zero"."""
    pass


def max_of_three(a, b, c):
    """Return the largest of the three numbers WITHOUT using max()."""
    pass


def is_leap_year(year):
    """A year is a leap year if it is divisible by 4, EXCEPT years divisible
    by 100 are not, EXCEPT years divisible by 400 are.
    2024 -> True, 1900 -> False, 2000 -> True, 2023 -> False"""
    pass


def fizzbuzz(n):
    """The most famous interview warm-up!
    Return "FizzBuzz" if n is divisible by 3 and 5, "Fizz" if only by 3,
    "Buzz" if only by 5, otherwise the number as a string: fizzbuzz(7) -> "7" """
    pass


def ticket_price(age):
    """Under 3: 0.  3 to 12: 5.  13 to 64: 12.  65 and up: 7."""
    pass


def is_vowel(ch):
    """Return True if the single character ch is a vowel (a e i o u),
    upper OR lower case."""
    pass


def same_length(a, b):
    """Return True if the strings have the same length.
    (This is the first check in CtCI 1.2 'Check Permutation' — strings of
    different lengths can't be permutations of each other.)"""
    pass
