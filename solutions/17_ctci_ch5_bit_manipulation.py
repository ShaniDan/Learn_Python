# Solutions for lesson 17 (CtCI Chapter 5). Compare with the book on PDF page 288.

def count_ones(n):
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count


def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


def single_number(nums):
    result = 0
    for x in nums:
        result ^= x
    return result


def insertion(n, m, i, j):
    ones_i_to_j = ((1 << (j - i + 1)) - 1) << i     # 1s at bits i..j
    cleared = n & ~ones_i_to_j
    return cleared | (m << i)


def flip_bit_to_win(n):
    current = 0      # length of the run of 1s ending here
    previous = 0     # length of the run before the last 0
    best = 1
    while n:
        if n & 1:
            current += 1
        else:
            previous = current if (n & 2) else 0
            current = 0
        best = max(best, previous + current + 1)
        n >>= 1
    return best


def bits_to_convert(a, b):
    return count_ones(a ^ b)


def pairwise_swap(n):
    return ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)


def next_bigger_same_ones(n):
    target = count_ones(n)
    candidate = n + 1
    while count_ones(candidate) != target:
        candidate += 1
    return candidate
