# =============================================================================
#  LESSON 17 — CtCI Chapter 5: Bit Manipulation
# =============================================================================
#  📖 READ FIRST:   Chapter 5 intro + questions   PDF page 124
#  ✅ SOLUTIONS:    PDF page 288
#
#  Computers store numbers in binary (base 2). 13 = 8 + 4 + 1 = 1101.
#     bit index:   3 2 1 0
#     13       =   1 1 0 1
#
#  Python note: Python ints have no fixed size (Java's int is 32 bits), so
#  "negative number" tricks from the book behave differently. In this lesson
#  we stick to NON-NEGATIVE numbers.
# =============================================================================


# --- 1. Seeing binary -------------------------------------------------------------------------

print(bin(13))              # 0b1101
print(format(13, "08b"))    # 00001101   (padded to 8 digits)
print(int("1101", 2))       # 13         (binary text → int)
print(0b1101)               # 13         (binary literal)


# --- 2. The operators ----------------------------------------------------------------------------
#       a = 1100 (12)   b = 1010 (10)
#   a & b   AND   1000  (8)    1 only where BOTH are 1
#   a | b   OR    1110  (14)   1 where EITHER is 1
#   a ^ b   XOR   0110  (6)    1 where they're DIFFERENT
#   ~a      NOT   (flips all bits — weird with Python's unlimited ints; avoid)
#   a << 1  shift left  11000 (24)  = multiply by 2
#   a >> 1  shift right  110  (6)   = floor-divide by 2

a, b = 0b1100, 0b1010
print(a & b, a | b, a ^ b, a << 1, a >> 1)    # 8 14 6 24 6


# --- 3. The core tricks (book PDF page 125) — memorize these four ----------------------------
#  A "mask" is a number with 1s exactly where you want to look/change.
#  1 << i   is a mask with only bit i set:   1 << 3 = 1000

def get_bit(n, i):
    return (n & (1 << i)) != 0        # is bit i a 1?

def set_bit(n, i):
    return n | (1 << i)               # force bit i to 1

def clear_bit(n, i):
    return n & ~(1 << i)              # force bit i to 0

def update_bit(n, i, bit_is_1):
    n = clear_bit(n, i)
    return n | ((1 if bit_is_1 else 0) << i)

print(get_bit(13, 2), set_bit(13, 1), clear_bit(13, 0))     # True 15 12


# --- 4. Other useful facts -------------------------------------------------------------------------
#   x ^ x == 0,  x ^ 0 == x    → XOR of a list cancels out pairs (find the odd one out!)
#   n & (n - 1)                 → n with its LOWEST 1-bit removed
#   n & 1                       → 1 if n is odd


# =============================================================================
#  EXERCISES — use bit operators (&, |, ^, <<, >>), not string tricks like
#  bin(n).count("1") (that works, but the point is to practice the operators).
# =============================================================================

def count_ones(n):
    """How many 1 bits does n have?   count_ones(13) -> 3   (1101)
    Loop: check n & 1, then shift n right."""
    pass


def is_power_of_two(n):
    """5.5 Debugger — the book asks what  (n & (n - 1)) == 0  means.
    Answer: n is a power of two (or 0)! Use it: return True for 1, 2, 4, 8...
    and False for 0 and everything else."""
    pass


def single_number(nums):
    """Every number appears twice except one. Find it using XOR.
    single_number([4, 1, 2, 1, 2]) -> 4"""
    pass


def insertion(n, m, i, j):
    """5.1 Insertion — insert the bits of m into n so that m starts at bit j
    and ends at bit i (bits i..j of n are replaced). Assume m fits.
    n = 10000000000 (1024), m = 10011 (19), i = 2, j = 6
    → 10001001100  (1100)
    Steps: build a mask that clears bits i..j of n, then OR in (m << i)."""
    pass


def flip_bit_to_win(n):
    """5.3 Flip Bit to Win — you may flip ONE 0-bit to 1. Return the length of
    the longest run of 1s you can make.
    flip_bit_to_win(1775)  # 11011101111  -> 8
    (n is a non-negative int; treat it as having plenty of leading zeros, so
    flip_bit_to_win(0) is 1.)"""
    pass


def bits_to_convert(a, b):
    """5.6 Conversion — how many bits must you flip to turn a into b?
    bits_to_convert(29, 15) -> 2     (11101 vs 01111)
    Hint: XOR shows which bits differ; then count the 1s."""
    pass


def pairwise_swap(n):
    """5.7 Pairwise Swap — swap every even bit with the odd bit next to it
    (bit 0 ↔ bit 1, bit 2 ↔ bit 3, ...). Assume n fits in 32 bits.
    pairwise_swap(0b10) -> 0b01      pairwise_swap(0b1001) -> 0b0110
    Hint: 0xAAAAAAAA has 1s at all odd positions; 0x55555555 at all even."""
    pass


def next_bigger_same_ones(n):
    """5.4 Next Number (part) — return the smallest number BIGGER than n that
    has the same number of 1 bits. You may brute-force it (keep trying n+1,
    n+2, ...) using your count_ones! The book shows a clever O(bits) way —
    read it after."""
    pass
