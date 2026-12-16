# =============================================================================
#  LESSON 04 — Functions
# =============================================================================
#  From now on, every exercise is a FUNCTION. In interviews you are almost
#  always asked to "write a function that ...", so get comfortable here.
# =============================================================================


# --- 1. Defining and calling a function --------------------------------------
#
#   def name(parameters):      ← "def" starts a function, ends with a colon
#       body                   ← the body is INDENTED (4 spaces)
#       return result          ← "return" sends a value back to the caller

def square(x):
    return x * x

print(square(4))        # 16  — "calling" the function with x = 4
print(square(10))       # 100
result = square(3) + 1  # a returned value can be used like any other value
print(result)           # 10


# --- 2. Indentation matters ---------------------------------------------------
#  Python uses indentation (not { } braces like Java in the book) to know
#  what belongs inside the function. VSCode indents for you after a colon.


# --- 3. Several parameters ----------------------------------------------------

def area(width, height):
    return width * height

print(area(3, 5))                   # 15
print(area(height=5, width=3))      # 15 — you can name the arguments


# --- 4. Default values --------------------------------------------------------

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Sam"))                 # Hello, Sam!
print(greet("Sam", "Hi"))           # Hi, Sam!


# --- 5. return vs print  (a VERY common beginner mix-up) ----------------------
#  print() just shows something on screen. return gives the value BACK so the
#  rest of your program can use it. A function without return gives back None.

def add_print(a, b):
    print(a + b)        # shows 5 but returns nothing

def add_return(a, b):
    return a + b

x = add_print(2, 3)     # prints 5
y = add_return(2, 3)    # prints nothing
print(x, y)             # None 5    ← x is None!

#  The checker tests what your functions RETURN, so always use return.


# --- 6. return ends the function immediately ---------------------------------

def describe(n):
    return "big"
    print("this line never runs")

# --- 7. Variables inside a function are local ---------------------------------

def make_total():
    total = 100         # 'total' only exists inside this function
    return total

# print(total)          # NameError — try uncommenting it


# --- 8. Docstrings --------------------------------------------------------------
#  A string right under the def line describes the function. Hover over a
#  function name in VSCode to see it.

def double(n):
    """Return n times two."""
    return n * 2


# =============================================================================
#  EXERCISES — replace each  pass  with code that RETURNS the answer.
#  Leave the def lines exactly as they are.
# =============================================================================

def add(a, b):
    """Return the sum of a and b.   add(2, 3) -> 5"""
    return a + b


def cube(n):
    """Return n to the power of 3.   cube(2) -> 8"""
    return n ** 3


def last_digit(n):
    """Return the last digit of a non-negative integer.   last_digit(1234) -> 4"""
    return n % 10


def full_name(first, last):
    """Return first and last joined by a space.   full_name("Ada", "Lovelace") -> "Ada Lovelace" """
    return first + " " + last


def shout(text):
    """Return text in UPPERCASE with "!" at the end.   shout("hi") -> "HI!" """
    return text.upper() + "!"


def is_even(n):
    """Return True if n is even, False otherwise. (Hint: one line, no 'if' needed.)"""
    return n % 2 == 0


def celsius_to_fahrenheit(c):
    """F = C * 9 / 5 + 32.   celsius_to_fahrenheit(100) -> 212.0"""
    return c * 9 / 5 + 32


def reverse(s):
    """Return the string reversed.   reverse("abc") -> "cba" """
    return s[::-1]


def power(base, exponent=2):
    """Return base ** exponent. If exponent isn't given, square it.
    power(3) -> 9      power(2, 5) -> 32"""
    return base ** exponent
