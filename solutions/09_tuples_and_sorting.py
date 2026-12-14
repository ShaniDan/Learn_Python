# Solutions for lesson 09.

def swap_pair(pair):
    a, b = pair
    return (b, a)


def min_max(nums):
    return (min(nums), max(nums))


def sort_by_length(words):
    return sorted(words, key=len)


def sort_students(students):
    return sorted(students, key=lambda s: (-s[1], s[0]))


def are_anagrams(a, b):
    return sorted(a.lower()) == sorted(b.lower())


def pair_up(keys, values):
    return dict(zip(keys, values))


def manhattan_distance(p, q):
    x1, y1 = p
    x2, y2 = q
    return abs(x1 - x2) + abs(y1 - y2)


def all_positive(nums):
    return all(n > 0 for n in nums)


def neighbors(cell, rows, cols):
    r, c = cell
    out = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            out.append((nr, nc))
    return out
