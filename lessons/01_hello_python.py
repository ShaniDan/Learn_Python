# =============================================================================
#  LESSON 01 — Hello, Python!
# =============================================================================
#
#  HOW EVERY LESSON WORKS
#  ----------------------
#  1. Read the explanations (lines starting with # are COMMENTS — Python
#     ignores them; they are notes for humans).
#  2. Run this file:  click the ▶ button in the top-right corner of VSCode
#     (or right-click → "Run Python File in Terminal"). Watch the output in
#     the TERMINAL panel at the bottom.
#  3. Scroll down to EXERCISES and replace each  ...  or  pass  with your code.
#  4. Check your answers:  press  Cmd+Shift+B   (or type in the terminal:
#     python3 check.py 1). Green ✔ = correct. Red ✘ tells you what's wrong.
#
#  Experiment freely! Change the examples, break things, run again. Errors
#  are how programmers learn — nothing you type here can hurt your computer.
# =============================================================================


# --- 1. print() shows things on the screen ----------------------------------

print("Hello, world!")
print("My first Python program.")
print(2 + 3)            # Python can do math: this prints 5
print("2 + 3")          # ...but inside quotes it's just text: prints 2 + 3


# --- 2. Variables are names for values --------------------------------------
#
#  Think of a variable as a labelled box. The  =  sign means "put the value
#  on the right into the box named on the left". It is NOT "equals" in the
#  math sense.

city = "Tashkent"
year = 2026
print(city)
print(year)

year = year + 1         # take the old value, add 1, store it back
print(year)             # 2027

#  Naming rules: letters, digits and _ only; can't start with a digit;
#  case matters (City and city are different). Python style uses
#  lower_case_with_underscores:   first_name, total_price, max_score


# --- 3. print() can take several things -------------------------------------

name = "Ada"
age = 36
print("Name:", name, "Age:", age)        # commas add a space between items
print(f"{name} is {age} years old.")     # an f-string: values go inside {}


# --- 4. Getting input (try this in the terminal) -----------------------------
#
#  input() asks the user to type something. Uncomment the two lines below
#  (delete the # at the start), run the file, and type your name.
#
#  your_name = input("What is your name? ")
#  print(f"Nice to meet you, {your_name}!")
#
#  (Put the # back when you're done, so the checker doesn't wait for typing.)


# =============================================================================
#  EXERCISES — replace each  ...  with a value. Then press Cmd+Shift+B.
# =============================================================================

# 1. Make a variable holding your name as text (text goes in "quotes").
my_name = "Shakhnoza"

# 2. Store the number of days in a week (a number — no quotes!).
days_in_week = 7

# 3. Store the text  Hello, Python!  exactly (capital H, comma, capital P, !).
greeting = "Hello, Python!"

# 4. Use the variables  minutes_per_hour  and  hours_per_day  below to compute
#    the minutes in a day. Write an EXPRESSION using the two variables, don't
#    type the number yourself.
minutes_per_hour = 60
hours_per_day = 24
minutes_per_day = minutes_per_hour * hours_per_day

# 5. Build the sentence  "I am learning Python in 2026"  using an f-string
#    and the variables  language  and  start_year.
language = "Python"
start_year = 2026
sentence = f"I am learning {language} in {start_year}"