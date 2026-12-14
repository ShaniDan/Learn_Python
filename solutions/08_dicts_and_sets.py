# Solutions for lesson 08.

def char_counts(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def most_common_char(s):
    counts = char_counts(s)
    return max(counts, key=counts.get)     # the key whose count is biggest


def is_unique(s):
    seen = set()
    for ch in s:
        if ch in seen:
            return False
        seen.add(ch)
    return True
    # one-liner: return len(set(s)) == len(s)


def is_permutation(a, b):
    if len(a) != len(b):
        return False
    return char_counts(a) == char_counts(b)


def word_lengths(words):
    return {w: len(w) for w in words}


def group_by_length(words):
    groups = {}
    for w in words:
        groups.setdefault(len(w), []).append(w)
    return groups


def common_items(a, b):
    return sorted(set(a) & set(b))


def two_sum(nums, target):
    seen = {}                       # number -> index
    for i, n in enumerate(nums):
        need = target - n
        if need in seen:
            return [seen[need], i]
        seen[n] = i
    return None


def first_unique_char(s):
    counts = char_counts(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1
