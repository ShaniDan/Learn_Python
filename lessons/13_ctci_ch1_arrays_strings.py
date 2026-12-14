# =============================================================================
#  LESSON 13 — CtCI Chapter 1: Arrays and Strings
# =============================================================================
#  📖 READ FIRST:   Chapter 1 intro + questions   PDF page 100
#  💡 HINTS:        PDF page 664 (try hints before looking at solutions!)
#  ✅ SOLUTIONS:    PDF page 204  (book code is Java — the IDEAS are what matter)
#
#  The book's code is Java. Here's how the Java ideas map to Python:
#     Java array  int[] a = new int[n]     →  a = [0] * n
#     Java String / StringBuilder          →  str  /  build a list, then "".join()
#     Java HashMap / HashSet               →  dict  /  set
#     Java char[] chars = s.toCharArray()  →  chars = list(s)
#     Java boolean[128] (ASCII table)      →  [False] * 128  with ord(ch) as the index
#
#  HOW TO WORK EACH PROBLEM (the book's method, Chapter VII, PDF page 72):
#    1. Listen — reread the problem; note every detail.
#    2. Example — make your own example, a big-ish one, not a special case.
#    3. Brute force — say/write the slow way first.
#    4. Optimize — look for BUD (lesson 12). Can a set/dict help?
#    5. Walk through — trace your idea on the example BEFORE coding.
#    6. Implement — write clean code.
#    7. Test — run small cases + edge cases (empty string, 1 char, all same).
# =============================================================================


# --- Warm-up: two techniques you'll use all chapter ---------------------------------

# Technique 1 — counting characters with a fixed-size list (the "Java array" way)
def letter_counts(s):
    counts = [0] * 26                       # one slot per letter a..z
    for ch in s:
        counts[ord(ch) - ord("a")] += 1
    return counts

print(letter_counts("abca")[:3])            # [2, 1, 1]

# Technique 2 — building a string efficiently
pieces = []
for word in ["build", "with", "join"]:
    pieces.append(word.upper())
print(" ".join(pieces))                     # BUILD WITH JOIN   (O(n), not O(n²))


# =============================================================================
#  EXERCISES — the book's Chapter 1 problems (described in my own words —
#  read the exact wording in the book). Problem numbers match the book.
# =============================================================================

def is_unique(s):
    """1.1 Is Unique — True if every character in s is different.
    Follow-up from the book: can you do it WITHOUT a set or dict?
    (Idea: sort the characters, then compare neighbors.)"""
    pass


def check_permutation(a, b):
    """1.2 Check Permutation — True if one string is a rearrangement of the
    other. Case-sensitive, spaces count.  "abc","bca" -> True"""
    pass


def urlify(s, true_length):
    """1.3 URLify — s has extra spaces at the end; only the first
    true_length characters are "real". Replace each space in the real part
    with "%20" and return the result.
    urlify("Mr John Smith    ", 13) -> "Mr%20John%20Smith"
    (Python strings are immutable, so return a new string. The book does it
    in place, walking backwards from the end — try that with a list as a bonus!)"""
    pass


def palindrome_permutation(s):
    """1.4 Palindrome Permutation — True if the letters of s could be
    rearranged into a palindrome. Ignore spaces and case.
    "Tact Coa" -> True  (e.g. "taco cat")
    Key insight: a palindrome has at most ONE character with an odd count."""
    pass


def one_away(a, b):
    """1.5 One Away — The 3 possible edits are: insert one char, remove one
    char, or replace one char. True if a and b are zero or one edit apart.
    "pale","ple" -> True   "pales","pale" -> True   "pale","bale" -> True
    "pale","bake" -> False"""
    pass


def string_compression(s):
    """1.6 String Compression — "aabcccccaaa" -> "a2b1c5a3".
    If the compressed version isn't SHORTER than s, return s unchanged.
    Assume only letters a-z / A-Z. Build with a list + join (lesson 12!)."""
    pass


def rotate_matrix(matrix):
    """1.7 Rotate Matrix — rotate an N x N matrix 90 degrees CLOCKWISE,
    IN PLACE (change matrix itself; return nothing).
        1 2 3        7 4 1
        4 5 6   →    8 5 2
        7 8 9        9 6 3
    Easiest in-place idea: transpose (swap m[i][j] with m[j][i] for j > i),
    then reverse each row. The book does it layer by layer — try both!"""
    pass


def zero_matrix(matrix):
    """1.8 Zero Matrix — if a cell is 0, set its whole row and column to 0.
    IN PLACE, return nothing. M x N (not necessarily square).
    Trap: if you zero things while scanning, new zeros spread everywhere.
    First record WHICH rows/cols have a zero, then zero them."""
    pass


def string_rotation(s1, s2):
    """1.9 String Rotation — True if s2 is a rotation of s1, e.g.
    "waterbottle" -> "erbottlewat". Use the  in  operator only ONCE.
    (Big hint: what does s1 + s1 contain?)"""
    pass
