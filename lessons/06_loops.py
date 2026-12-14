# =============================================================================
#  LESSON 06 — Loops: doing things again and again
# =============================================================================


# --- 1. for loops over a range of numbers -------------------------------------------
#  range(5)        → 0, 1, 2, 3, 4          (stops BEFORE 5)
#  range(2, 6)     → 2, 3, 4, 5
#  range(0, 10, 3) → 0, 3, 6, 9             (step of 3)
#  range(5, 0, -1) → 5, 4, 3, 2, 1          (counting down)

for i in range(5):
    print("i is", i)


# --- 2. for loops over a string (one character at a time) ------------------------

for ch in "hey":
    print(ch)

# When you need the index too, loop over range(len(s)):
s = "abc"
for i in range(len(s)):
    print(i, s[i])


# --- 3. The "accumulator" pattern — the most important loop pattern ---------------
#  Start a variable before the loop, update it inside, use it after.

total = 0
for n in range(1, 6):
    total += n
print("1+2+3+4+5 =", total)     # 15

count = 0
for ch in "banana":
    if ch == "a":
        count += 1
print("a appears", count, "times")

reversed_s = ""
for ch in "hello":
    reversed_s = ch + reversed_s        # put each new char in front
print(reversed_s)                        # olleh


# --- 4. while loops: repeat as long as a condition is True ----------------------

n = 1234
digits = 0
while n > 0:
    n = n // 10      # chop off the last digit
    digits += 1
print("digits:", digits)    # 4
#  ⚠️ If the condition never becomes False the loop runs forever.
#     Press Ctrl+C in the terminal to stop a stuck program.


# --- 5. break and continue ------------------------------------------------------------

for n in range(10):
    if n == 3:
        continue    # skip the rest of THIS round, go to the next n
    if n == 6:
        break       # leave the loop completely
    print(n)        # 0 1 2 4 5


# --- 6. Returning from inside a loop ---------------------------------------------------
#  A classic pattern: return False as soon as you find a problem, and
#  return True only after the loop checked everything.

def all_digits(s):
    for ch in s:
        if not ch.isdigit():
            return False    # found a non-digit → done, no need to look further
    return True             # loop finished without finding a problem

print(all_digits("123"), all_digits("12a"))    # True False


# --- 7. Nested loops — a loop inside a loop --------------------------------------------
#  Used for comparing every pair, or walking a grid. (Lesson 12: this is O(n²).)

for row in range(3):
    line = ""
    for col in range(3):
        line += f"({row},{col}) "
    print(line)


# =============================================================================
#  EXERCISES — use loops (not built-in shortcuts like sum() or s[::-1]).
# =============================================================================

def sum_to(n):
    """Return 1 + 2 + ... + n.   sum_to(4) -> 10.   sum_to(0) -> 0"""
    pass


def factorial(n):
    """Return n! = 1 * 2 * ... * n.   factorial(5) -> 120.   factorial(0) -> 1"""
    pass


def count_vowels(s):
    """Count the vowels (aeiou, any case) in s.   count_vowels("Hello World") -> 3"""
    pass


def reverse_string(s):
    """Reverse s with a loop.   reverse_string("abc") -> "cba" """
    pass


def count_digits(n):
    """How many digits does a positive integer have? Use a while loop.
    count_digits(9) -> 1    count_digits(12345) -> 5"""
    pass


def sum_of_digits(n):
    """sum_of_digits(1234) -> 10.  Use % 10 and // 10 in a while loop."""
    pass


def is_prime(n):
    """Return True if n is prime (only divisible by 1 and itself).
    1 is not prime. 2 is prime. Hint: try dividing by every number from 2
    up to n-1 — and return False the moment one divides evenly."""
    pass


def is_palindrome(s):
    """True if s reads the same backwards. Compare s[i] with s[-1 - i].
    is_palindrome("racecar") -> True   is_palindrome("abca") -> False"""
    pass


def first_repeated_char(s):
    """Return the first character that appears again LATER in s, or None.
    first_repeated_char("abcbd") -> "b"    first_repeated_char("abc") -> None
    Hint: a nested loop that compares s[i] with every s[j] after it."""
    pass
