# Solutions for lesson 13 (CtCI Chapter 1). Compare with the book's ideas on PDF page 204.

def is_unique(s):
    # O(n) time, O(n) space with a set.
    seen = set()
    for ch in s:
        if ch in seen:
            return False
        seen.add(ch)
    return True
    # No-extra-structure version, O(n log n):
    #   chars = sorted(s)
    #   return all(chars[i] != chars[i + 1] for i in range(len(chars) - 1))


def check_permutation(a, b):
    if len(a) != len(b):
        return False
    counts = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        counts[ch] = counts.get(ch, 0) - 1
        if counts[ch] < 0:
            return False
    return True


def urlify(s, true_length):
    # Bonus: the book's in-place, backwards approach on a list of characters.
    real = s[:true_length]
    spaces = real.count(" ")
    chars = list(real) + [""] * (spaces * 2)
    write = len(chars) - 1
    for read in range(true_length - 1, -1, -1):
        if chars[read] == " ":
            chars[write - 2:write + 1] = ["%", "2", "0"]
            write -= 3
        else:
            chars[write] = chars[read]
            write -= 1
    return "".join(chars)
    # Simple version:  return s[:true_length].replace(" ", "%20")


def palindrome_permutation(s):
    counts = {}
    for ch in s.lower():
        if ch != " ":
            counts[ch] = counts.get(ch, 0) + 1
    odd = sum(1 for c in counts.values() if c % 2 == 1)
    return odd <= 1


def one_away(a, b):
    if abs(len(a) - len(b)) > 1:
        return False
    shorter, longer = (a, b) if len(a) <= len(b) else (b, a)
    i = j = 0
    found_difference = False
    while i < len(shorter) and j < len(longer):
        if shorter[i] != longer[j]:
            if found_difference:
                return False
            found_difference = True
            if len(shorter) == len(longer):   # replace: move both
                i += 1
        else:
            i += 1                            # match: move shorter
        j += 1                                # always move longer
    return True


def string_compression(s):
    pieces = []
    count = 0
    for i in range(len(s)):
        count += 1
        if i + 1 == len(s) or s[i] != s[i + 1]:
            pieces.append(s[i] + str(count))
            count = 0
    compressed = "".join(pieces)
    return compressed if len(compressed) < len(s) else s


def rotate_matrix(matrix):
    n = len(matrix)
    for i in range(n):                 # transpose
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:                 # reverse each row
        row.reverse()


def zero_matrix(matrix):
    zero_rows, zero_cols = set(), set()
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if matrix[r][c] == 0:
                zero_rows.add(r)
                zero_cols.add(c)
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0


def string_rotation(s1, s2):
    return len(s1) == len(s2) and s2 in s1 + s1
