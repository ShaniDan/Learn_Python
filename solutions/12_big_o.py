# Solutions for lesson 12.

answer_1 = "O(n)"
answer_2 = "O(n^2)"
answer_3 = "O(a * b)"
answer_4 = "O(log n)"
answer_5 = "O(n log n)"
answer_6 = "O(2^n)"
answer_7 = "O(n^2)"
answer_8 = "O(k)"


def has_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False


def count_common(a, b):
    return len(set(a) & set(b))


def pair_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return True
        if s < target:
            left += 1
        else:
            right -= 1
    return False


def build_string(n):
    return ",".join(str(i) for i in range(n))
