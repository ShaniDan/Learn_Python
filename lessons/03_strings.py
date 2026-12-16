# =============================================================================
#  LESSON 03 — Strings (text)
# =============================================================================
#  Strings show up in a LOT of interview questions (CtCI Chapter 1 is half
#  strings), so this lesson matters. Run it and read along.
# =============================================================================


# --- 1. Creating strings ------------------------------------------------------

a = "double quotes"
b = 'single quotes work too'
c = """triple quotes
can span several lines"""
print(len("hello"))         # 5 — len() gives the number of characters


# --- 2. Indexing: grabbing one character -------------------------------------
#
#   word:    p   y   t   h   o   n
#   index:   0   1   2   3   4   5        ← counting starts at 0!
#   index:  -6  -5  -4  -3  -2  -1        ← negative counts from the end

word = "python"
print(word[0])      # p
print(word[5])      # n
print(word[-1])     # n   (last character — very handy)
# print(word[6])    # IndexError! There is no index 6. Try uncommenting it.


# --- 3. Slicing: grabbing a piece  word[start:stop]  --------------------------
#  start is INCLUDED, stop is EXCLUDED.

print(word[0:3])    # pyt
print(word[2:])     # thon   (no stop = to the end)
print(word[:2])     # py     (no start = from the beginning)
print(word[::-1])   # nohtyp (step -1 = reversed!)  ← remember this one


# --- 4. Strings can't be changed ("immutable") -------------------------------
#  word[0] = "P"   ← this is an error. Instead, build a NEW string:

capitalized = "P" + word[1:]
print(capitalized)  # Python


# --- 5. Useful string methods -------------------------------------------------

s = "  Hello World  "
print(s.strip())            # "Hello World"   remove spaces at both ends
print(s.lower())            # "  hello world  "
print(s.upper())            # "  HELLO WORLD  "
print(s.replace("l", "L"))  # "  HeLLo WorLd  "
print("a,b,c".split(","))   # ['a', 'b', 'c']   (a list — lesson 07)
print("-".join(["a", "b"])) # "a-b"
print("hello".count("l"))   # 2
print("hello".find("ll"))   # 2  (index where it starts, -1 if not found)
print("ell" in "hello")     # True
print("hello".startswith("he"), "hello".endswith("lo"))  # True True
print("abc123".isalpha(), "123".isdigit())               # False True


# --- 6. Combining strings -----------------------------------------------------

first, last = "Grace", "Hopper"
print(first + " " + last)           # + joins strings
print("ha" * 3)                     # hahaha
print(f"{first} {last} has {len(first + last)} letters")


# --- 7. Characters are numbers underneath ------------------------------------
#  ord() gives a character's code, chr() goes back. Used in CtCI 1.1 & 1.4.

print(ord("a"), ord("b"), ord("z"))     # 97 98 122
print(chr(97))                          # a
print(ord("c") - ord("a"))              # 2  → "c" is letter #2 (counting from 0)


# =============================================================================
#  EXERCISES — use the variable  text  in each answer (don't type the answer).
# =============================================================================

text = "Cracking the Coding Interview"

# 1. The first character of  text.
first_char = text[0]

# 2. The last character of  text  (use a negative index).
last_char = text[-1]

# 3. The first word, "Cracking", using a slice.
first_word = text[0:8]

# 4. text  reversed.
reversed_text = text[::-1]

# 5. text  in all lowercase.
lowercase = text.lower()

# 6. How many times the letter "i" (lowercase) appears in  text.
count_i = text.count("i")

# 7. A list of the words in  text  (use .split()).
words = text.split()

# 8. text  with every space replaced by "%20"  (this is CtCI problem 1.3!).
urlified = text.replace(" ", "%20")

# 9. Is the word "Coding" inside  text?  (a bool)
has_coding = "Coding" in text

# 10. The position of "c" in the alphabet, counting from 0 ("a" = 0, "b" = 1),
#     using ord().
letter = "c"
letter_position = ord(letter) - ord("a")
