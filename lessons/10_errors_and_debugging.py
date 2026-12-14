# =============================================================================
#  LESSON 10 — Errors and debugging
# =============================================================================
#  Everyone's code breaks. Good programmers are good at FIXING it fast.
# =============================================================================


# --- 1. Reading an error message (a "traceback") --------------------------------------
#
#   Traceback (most recent call last):
#     File ".../10_errors_and_debugging.py", line 42, in <module>
#       print(average([]))
#     File ".../10_errors_and_debugging.py", line 12, in average
#       return sum(nums) / len(nums)
#   ZeroDivisionError: division by zero
#
#  Read it from the BOTTOM up:
#    • last line = WHAT went wrong (the error type + message)
#    • the lines above = WHERE (file, line number, the code). Cmd+click the
#      file path in the VSCode terminal to jump straight to that line.


# --- 2. Common error types --------------------------------------------------------------
#   SyntaxError       you typed something Python can't read (missing : or ) )
#   IndentationError  indentation is off
#   NameError         using a variable that doesn't exist (typo?)
#   TypeError         wrong kind of value:  "age: " + 5
#   IndexError        list/string index past the end
#   KeyError          dict key that doesn't exist
#   ValueError        right type, bad value:  int("hello")
#   ZeroDivisionError dividing by 0
#   AttributeError    "abc".push()  — strings have no .push
#
#  Try it: uncomment one line at a time and run the file.
# print("age: " + 5)
# print([1, 2, 3][10])
# print({"a": 1}["b"])
# print(int("hello"))


# --- 3. Handling errors with try / except ---------------------------------------------

def to_int(text):
    try:
        return int(text)            # try something that might fail
    except ValueError:
        return None                 # run this ONLY if that error happened

print(to_int("42"), to_int("oops"))     # 42 None

#  Catch the SPECIFIC error you expect. A bare "except:" hides real bugs.


# --- 4. Raising your own errors -----------------------------------------------------------
#  When a function gets input that makes no sense, raise an error loudly
#  instead of returning garbage.

def sqrt_int(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    return int(n ** 0.5)

try:
    sqrt_int(-4)
except ValueError as e:
    print("Caught:", e)             # Caught: n must be non-negative


# --- 5. assert: a quick self-check --------------------------------------------------------

assert sqrt_int(16) == 4            # silent when True, crashes when False
#  Writing a few asserts after a function is a great habit — the book
#  (Chapter 7 "Technical Questions", PDF page 72) says to always TEST your
#  code with small examples and edge cases (empty input, one item, negatives).


# --- 6. Using the VSCode DEBUGGER  (do this once — it's a superpower) ---------------------
#
#  1. Click in the margin LEFT of the line number on the line marked  ← BREAKPOINT
#     below. A red dot appears.
#  2. Press F5 (or Run → Start Debugging, choose "Python File").
#  3. The program PAUSES at the red dot. On the left you can see every
#     variable's current value.
#  4. Press F10 ("step over") to run one line at a time and watch the values
#     change. F11 steps INTO a function. Shift+F5 stops.
#
#  Use it now to find the bug in  buggy_count_negatives  (exercise 5).

def demo_loop():
    total = 0
    for i in range(4):
        total += i * i              # ← BREAKPOINT: put the red dot here
    return total

demo_loop()

#  Or the old-school way: add print() calls to see what's happening:
#      print(f"DEBUG i={i} total={total}")


# =============================================================================
#  EXERCISES
# =============================================================================

def safe_divide(a, b):
    """Return a / b, or None if b is 0. Use try/except ZeroDivisionError."""
    pass


def parse_number(text):
    """Turn text into an int if possible, else a float, else return None.
    "42" -> 42     "3.5" -> 3.5     "abc" -> None
    Hint: try int() first; if that raises ValueError, try float()."""
    pass


def get_or_default(d, key, default):
    """Return d[key], or default if the key is missing. Use try/except KeyError
    (yes, d.get would work — practice try/except here)."""
    pass


def check_age(age):
    """Return age if it is between 0 and 150 (inclusive).
    Otherwise RAISE a ValueError (any message)."""
    pass


def buggy_count_negatives(nums):
    """This function has a BUG. It should count the negative numbers, but
    count_negatives([-1, -2, 3]) returns the wrong answer. Use the debugger
    (or print) to find and fix it. Delete the 'pass' line below when done
    fixing — then the checker will start testing it."""
    pass
    count = 0
    for i in range(1, len(nums)):
        if nums[i] < 0:
            count += 1
    return count


def buggy_average(nums):
    """Should return the average of nums, or 0 for an empty list.
    It has TWO bugs. Fix them (and delete the 'pass')."""
    pass
    total = 0
    for n in nums:
        total = n
    return total / len(nums)
