from _helpers import need, test


def check_count_ones(m):
    f = need(m, "count_ones")
    for n in [0, 1, 13, 255, 1024, 1775]:
        test(f, n, want=bin(n).count("1"))


def check_is_power_of_two(m):
    f = need(m, "is_power_of_two")
    for n in [0, 1, 2, 3, 4, 6, 8, 1024, 1023, 1 << 40]:
        test(f, n, want=n > 0 and n & (n - 1) == 0)


def check_single_number(m):
    f = need(m, "single_number")
    test(f, [4, 1, 2, 1, 2], want=4)
    test(f, [7], want=7)


def check_insertion(m):
    f = need(m, "insertion")
    test(f, 0b10000000000, 0b10011, 2, 6, want=0b10001001100)
    test(f, 0b11111111111, 0b10011, 2, 6, want=0b11111001111)
    test(f, 0, 0b1, 0, 0, want=1)


def check_flip_bit_to_win(m):
    f = need(m, "flip_bit_to_win")
    for n, want in [(1775, 8), (0, 1), (1, 2), (0b111, 4), (0b1011, 4), (0b10001, 2)]:
        test(f, n, want=want)


def check_bits_to_convert(m):
    f = need(m, "bits_to_convert")
    test(f, 29, 15, want=2)
    test(f, 5, 5, want=0)
    test(f, 0, 255, want=8)


def check_pairwise_swap(m):
    f = need(m, "pairwise_swap")
    for n, want in [(0b10, 0b01), (0b1001, 0b0110), (0b111000, 0b110100), (0, 0)]:
        test(f, n, want=want)


def check_next_bigger_same_ones(m):
    f = need(m, "next_bigger_same_ones")
    for n, want in [(0b1, 0b10), (0b110, 0b1001), (13948, 13967), (0b0111, 0b1011)]:
        test(f, n, want=want)
