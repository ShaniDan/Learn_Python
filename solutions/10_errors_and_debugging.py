# Solutions for lesson 10.

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def parse_number(text):
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return None


def get_or_default(d, key, default):
    try:
        return d[key]
    except KeyError:
        return default


def check_age(age):
    if age < 0 or age > 150:
        raise ValueError(f"age out of range: {age}")
    return age


def buggy_count_negatives(nums):
    # Bug: range(1, ...) skipped index 0. Fix: start at 0 (or just loop over nums).
    count = 0
    for n in nums:
        if n < 0:
            count += 1
    return count


def buggy_average(nums):
    # Bug 1: total = n  overwrote instead of adding (should be +=).
    # Bug 2: empty list caused ZeroDivisionError.
    if not nums:
        return 0
    total = 0
    for n in nums:
        total += n
    return total / len(nums)
