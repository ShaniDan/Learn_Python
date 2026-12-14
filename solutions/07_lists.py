# Solutions for lesson 07.

def find_max(nums):
    biggest = nums[0]
    for n in nums:
        if n > biggest:
            biggest = n
    return biggest


def count_evens(nums):
    return len([n for n in nums if n % 2 == 0])


def reverse_list(nums):
    out = []
    for i in range(len(nums) - 1, -1, -1):
        out.append(nums[i])
    return out


def reverse_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


def remove_duplicates(nums):
    out = []
    for n in nums:
        if n not in out:
            out.append(n)
    return out


def squares_of_odds(nums):
    return [n * n for n in nums if n % 2 == 1]


def second_largest(nums):
    distinct = sorted(remove_duplicates(nums))
    if len(distinct) < 2:
        return None
    return distinct[-2]


def make_grid(rows, cols, value):
    return [[value] * cols for _ in range(rows)]


def column(grid, c):
    return [row[c] for row in grid]


def merge_sorted(a, b):
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])     # one of these is empty; the other holds the leftovers
    out.extend(b[j:])
    return out
