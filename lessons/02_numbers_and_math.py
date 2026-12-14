# =============================================================================
#  LESSON 02 — Numbers, math and types
# =============================================================================
#  Run this file (▶) and compare each printed line with the comment next to it.
# =============================================================================


# --- 1. Two kinds of numbers -------------------------------------------------
#  int   = whole numbers:   7, -3, 0, 1_000_000  (underscores are just for reading)
#  float = decimal numbers: 3.14, -0.5, 2.0

print(type(7))          # <class 'int'>
print(type(7.0))        # <class 'float'>
print(type("7"))        # <class 'str'>  — text, NOT a number!


# --- 2. Arithmetic operators -------------------------------------------------

print(7 + 2)    # 9    addition
print(7 - 2)    # 5    subtraction
print(7 * 2)    # 14   multiplication
print(7 / 2)    # 3.5  division ALWAYS gives a float
print(7 // 2)   # 3    floor division: divide and throw away the remainder
print(7 % 2)    # 1    modulo: the REMAINDER after dividing
print(7 ** 2)   # 49   power (7 squared)

#  % is used constantly in interview problems:
#    n % 2 == 0      → n is even
#    n % 10          → last digit of n   (1234 % 10 == 4)
#    n // 10         → n without its last digit (1234 // 10 == 123)

print(1234 % 10, 1234 // 10)     # 4 123


# --- 3. Order of operations: same as math (PEMDAS) ---------------------------

print(2 + 3 * 4)        # 14
print((2 + 3) * 4)      # 20


# --- 4. Converting between types ---------------------------------------------

print(int("42") + 1)    # 43   text → int
print(float("2.5"))     # 2.5
print(str(42) + "!")    # 42!  int → text
print(int(3.99))        # 3    int() chops off the decimals (it doesn't round)
print(round(3.99))      # 4
print(abs(-5))          # 5    absolute value
print(max(3, 9, 4), min(3, 9, 4))   # 9 3


# --- 5. Shortcut operators ---------------------------------------------------

score = 10
score += 5      # same as score = score + 5
score *= 2      # same as score = score * 2
print(score)    # 30


# --- 6. Booleans: True and False ----------------------------------------------
#  Comparisons produce a bool (True/False):

print(5 > 3)        # True
print(5 == 3)       # False   (== compares; = assigns!)
print(5 != 3)       # True    (!= means "not equal")
print(10 % 2 == 0)  # True    (10 is even)


# =============================================================================
#  EXERCISES — replace each  ...  with an EXPRESSION that computes the answer
#  using the given variables (don't just type the final number).
# =============================================================================

# 1. The last digit of  n.
n = 98765
last_digit = n % 10

# 2.  n  with its last digit removed (should become 9876).
without_last_digit = n // 10

# 3. How many full weeks fit in 100 days, and how many days are left over?
days = 100
full_weeks = days // 7
leftover_days = days % 7

# 4. The average of these three test scores (a float).
score1 = 80
score2 = 95
score3 = 77
average = sum([score1, score2, score3]) / 3

# 5. Is  big_number  even? Store a bool (True/False) by using % and ==.
big_number = 123456789
is_even = big_number % 2 == 0

# 6.  2  to the power of  10.
two_to_the_ten = 2 ** 10

# 7. Convert the text  price_text  into a float and add 1.5 to it.
price_text = "19.99"
new_price = float(price_text) + 1.5
