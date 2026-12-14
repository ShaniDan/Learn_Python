from itertools import permutations as _perms

import _helpers as H
from _helpers import Fail, ensure, expect, need, test, time_limit


def check_sum_list(m):
    f = need(m, "sum_list")
    test(f, [], want=0)
    test(f, [1, 2, 3, 4], want=10)


def check_fib(m):
    f = need(m, "fib")
    for n, want in [(0, 0), (1, 1), (2, 1), (10, 55)]:
        test(f, n, want=want)
    with time_limit(2, "fib(90)"):
        test(f, 90, want=2880067194370816120)


def check_triple_step(m):
    f = need(m, "triple_step")
    for n, want in [(0, 1), (1, 1), (2, 2), (3, 4), (4, 7), (10, 274)]:
        test(f, n, want=want)
    with time_limit(2, "triple_step(50)"):
        test(f, 50, want=10562230626642)


def check_robot_paths(m):
    f = need(m, "robot_paths")
    test(f, [[0, 0], [0, 0]], want=2)
    test(f, [[0, 0, 0], [0, 1, 0], [0, 0, 0]], want=2)
    test(f, [[0, 1], [1, 0]], want=0)
    test(f, [[1]], want=0)
    with time_limit(2, "robot_paths on a 16x16 grid"):
        test(f, [[0] * 16 for _ in range(16)], want=155117520)


def check_magic_index(m):
    f = need(m, "magic_index")
    test(f, [-40, -20, -1, 1, 2, 3, 5, 7, 9, 12, 13], want=7)
    test(f, [1, 2, 3], want=-1)
    test(f, [0], want=0)
    test(f, [], want=-1)


def _canon(list_of_lists):
    return sorted(tuple(sorted(x)) for x in list_of_lists)


def check_power_set(m):
    f = need(m, "power_set")
    H.CURRENT_CALL = "power_set([1, 2, 3])"
    got = H.call(f, [1, 2, 3])
    want = [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
    ensure(isinstance(got, list) and _canon(got) == _canon(want),
           f"power_set([1, 2, 3]) should contain these 8 subsets (any order): {want}\n   got: {got!r}")
    expect(_canon(H.call(f, [])), [()], "power_set([]) (should be [[]])")


def check_recursive_multiply(m):
    f = need(m, "recursive_multiply")
    for a, b in [(3, 4), (1, 1), (7, 13), (12345, 678)]:
        test(f, a, b, want=a * b)


def check_permutations(m):
    f = need(m, "permutations")
    for s in ["abc", "a", "abcd"]:
        H.CURRENT_CALL = f"permutations({s!r})"
        got = H.call(f, s)
        want = sorted("".join(p) for p in _perms(s))
        expect(sorted(got) if isinstance(got, list) else got, want, H.CURRENT_CALL + " (sorted)")


def check_permutations_with_dups(m):
    f = need(m, "permutations_with_dups")
    for s in ["aab", "aaa", "abca"]:
        H.CURRENT_CALL = f"permutations_with_dups({s!r})"
        got = H.call(f, s)
        want = sorted(set("".join(p) for p in _perms(s)))
        expect(sorted(got) if isinstance(got, list) else got, want, H.CURRENT_CALL + " (sorted)")


def check_parens(m):
    f = need(m, "parens")
    H.CURRENT_CALL = "parens(3)"
    got = H.call(f, 3)
    expect(sorted(got) if isinstance(got, list) else got,
           sorted(["((()))", "(()())", "(())()", "()(())", "()()()"]), "parens(3) (sorted)")
    expect(len(H.call(f, 6)), 132, "len(parens(6))")


def check_coins(m):
    f = need(m, "coins")
    for n, want in [(0, 1), (4, 1), (5, 2), (10, 4), (25, 13), (100, 242)]:
        test(f, n, want=want)
    with time_limit(2, "coins(1000)"):
        test(f, 1000, want=142511)


def _simulate(moves, n):
    towers = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for frm, to in moves:
        if not towers[frm]:
            raise Fail(f"Move {frm}→{to}: tower {frm} is empty!")
        disk = towers[frm][-1]
        if towers[to] and towers[to][-1] < disk:
            raise Fail(f"Move {frm}→{to}: can't put disk {disk} on top of smaller disk {towers[to][-1]}.")
        towers[to].append(towers[frm].pop())
    return towers


def check_tower_of_hanoi(m):
    f = need(m, "tower_of_hanoi")
    for n in [1, 2, 3, 6]:
        H.CURRENT_CALL = f"tower_of_hanoi({n})"
        moves = f(n)
        expect(len(moves), 2 ** n - 1, f"number of moves for tower_of_hanoi({n})")
        towers = _simulate(moves, n)
        ensure(towers["C"] == list(range(n, 0, -1)), f"After tower_of_hanoi({n}) not all disks are on C.")
