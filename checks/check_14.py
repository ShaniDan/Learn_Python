import _helpers as H
from _helpers import LLNode, build_list, call_raw, ensure, expect, list_values, need


def _show(values):
    return " → ".join(map(str, values)) if values else "(empty)"


def check_length(m):
    f = need(m, "length")
    for vals in [[], [1], [1, 2, 3, 4]]:
        expect(call_raw(f, build_list(vals)), len(vals), f"length({_show(vals)})")


def check_reverse(m):
    f = need(m, "reverse")
    for vals in [[1, 2, 3], [1], []]:
        H.CURRENT_CALL = f"reverse({_show(vals)})"
        expect(list_values(f(build_list(vals))), vals[::-1], H.CURRENT_CALL)


def check_remove_dups(m):
    f = need(m, "remove_dups")
    for vals in [[1, 2, 1, 3, 2], [1, 1, 1], [5], [1, 2, 3], []]:
        head = build_list(vals)
        H.CURRENT_CALL = f"remove_dups({_show(vals)})"
        f(head)
        want = list(dict.fromkeys(vals))
        expect(list_values(head), want, f"After {H.CURRENT_CALL} the list")


def check_kth_to_last(m):
    f = need(m, "kth_to_last")
    vals = [1, 2, 3, 4]
    for k, want in [(1, 4), (2, 3), (4, 1)]:
        H.CURRENT_CALL = f"kth_to_last({_show(vals)}, {k})"
        expect(f(build_list(vals), k), want, H.CURRENT_CALL)


def check_delete_middle_node(m):
    f = need(m, "delete_middle_node")
    head = build_list(["a", "b", "c", "d", "e"])
    target = head.next.next
    H.CURRENT_CALL = "delete_middle_node(node 'c' in a → b → c → d → e)"
    f(target)
    expect(list_values(head), ["a", "b", "d", "e"], "After deleting 'c' the list")


def check_partition(m):
    f = need(m, "partition")
    for vals, x in [([3, 5, 8, 5, 10, 2, 1], 5), ([1, 2, 3], 0), ([3, 2, 1], 2), ([], 1)]:
        H.CURRENT_CALL = f"partition({_show(vals)}, {x})"
        got = list_values(f(build_list(vals), x))
        ensure(sorted(got) == sorted(vals), f"{H.CURRENT_CALL} lost or added nodes: got {_show(got)}")
        seen_big = False
        for v in got:
            if v >= x:
                seen_big = True
            elif seen_big:
                raise H.Fail(f"{H.CURRENT_CALL} returned {_show(got)}: {v} < {x} comes after a value >= {x}")


def check_sum_lists(m):
    f = need(m, "sum_lists")
    for a, b, want in [([7, 1, 6], [5, 9, 2], [2, 1, 9]), ([9, 9], [1], [0, 0, 1]),
                       ([0], [0], [0]), ([5], [5], [0, 1])]:
        H.CURRENT_CALL = f"sum_lists({_show(a)}, {_show(b)})"
        expect(list_values(f(build_list(a), build_list(b))), want, H.CURRENT_CALL)


def check_is_palindrome(m):
    f = need(m, "is_palindrome")
    for vals, want in [([1, 2, 1], True), ([1, 2, 2, 1], True), ([1, 2], False), ([7], True),
                       ([], True), ([1, 2, 3, 1], False)]:
        H.CURRENT_CALL = f"is_palindrome({_show(vals)})"
        expect(f(build_list(vals)), want, H.CURRENT_CALL)


def check_intersection(m):
    f = need(m, "intersection")
    shared = build_list([7, 2, 1])
    a = LLNode(3, LLNode(1, LLNode(5, shared)))
    b = LLNode(4, LLNode(6, shared))
    H.CURRENT_CALL = "intersection(3 → 1 → 5 → [7 → 2 → 1], 4 → 6 → [7 → 2 → 1])"
    got = f(a, b)
    ensure(got is shared, f"{H.CURRENT_CALL} should return the shared node with data 7 "
                          f"(the same object), got {got!r}")
    H.CURRENT_CALL = "intersection of two separate lists [1, 2, 3] and [1, 2, 3]"
    ensure(f(build_list([1, 2, 3]), build_list([1, 2, 3])) is None,
           "Lists with equal VALUES but different nodes don't intersect — expected None.")


def check_loop_detection(m):
    f = need(m, "loop_detection")
    head = build_list(["A", "B", "C", "D", "E"])
    c = head.next.next
    c.next.next.next = c          # E → C
    H.CURRENT_CALL = "loop_detection(A → B → C → D → E → back to C)"
    with H.time_limit(2, H.CURRENT_CALL + " (walking until None never ends on a looped list!)"):
        got = f(head)
    ensure(got is c, f"{H.CURRENT_CALL} should return node C, got {got!r}")
    H.CURRENT_CALL = "loop_detection(1 → 2 → 3)"
    ensure(f(build_list([1, 2, 3])) is None, "A list without a loop should return None.")
