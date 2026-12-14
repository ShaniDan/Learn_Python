import _helpers as H
from _helpers import TNode, ensure, expect, height, inorder, need, test, tree

SAMPLE = (8, (4, (2,), (6,)), (10, None, (20,)))


def check_in_order(m):
    f = need(m, "in_order")
    H.CURRENT_CALL = "in_order(sample tree)"
    expect(f(tree(SAMPLE)), [2, 4, 6, 8, 10, 20], "in_order(the tree from the top of the lesson)")
    expect(f(None), [], "in_order(None)")


def check_pre_order(m):
    f = need(m, "pre_order")
    H.CURRENT_CALL = "pre_order(sample tree)"
    expect(f(tree(SAMPLE)), [8, 4, 2, 6, 10, 20], "pre_order(the tree from the top of the lesson)")
    expect(f(None), [], "pre_order(None)")


def check_tree_height(m):
    f = need(m, "tree_height")
    H.CURRENT_CALL = "tree_height"
    expect(f(None), 0, "tree_height(None)")
    expect(f(TNode(1)), 1, "tree_height(single node)")
    expect(f(tree(SAMPLE)), 3, "tree_height(sample tree)")
    expect(f(tree((1, (2, (3, (4,)))))), 4, "tree_height(a chain of 4 going left)")


def check_route_between_nodes(m):
    f = need(m, "route_between_nodes")
    g = {"A": ["B", "C"], "B": ["D"], "C": ["D", "A"], "D": [], "E": ["A"]}
    test(f, g, "A", "D", want=True)
    test(f, g, "D", "A", want=False)
    test(f, g, "E", "D", want=True)
    test(f, g, "A", "E", want=False)
    test(f, g, "A", "A", want=True)


def check_minimal_tree(m):
    f = need(m, "minimal_tree")
    for vals in [[1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [5], []]:
        H.CURRENT_CALL = f"minimal_tree({vals})"
        root = f(list(vals))
        expect(inorder(root), vals, f"in-order values of the tree from {H.CURRENT_CALL}")
        best = len(vals).bit_length()
        ensure(height(root) == best, f"{H.CURRENT_CALL} has height {height(root)}, but {best} is possible.")


def check_list_of_depths(m):
    f = need(m, "list_of_depths")
    H.CURRENT_CALL = "list_of_depths(sample tree)"
    expect(f(tree(SAMPLE)), [[8], [4, 10], [2, 6, 20]], H.CURRENT_CALL)
    expect(f(None), [], "list_of_depths(None)")


def check_check_balanced(m):
    f = need(m, "check_balanced")
    cases = [
        (SAMPLE, True, "sample tree"),
        (None, True, "empty tree"),
        ((1, (2, (3,))), False, "1 → left 2 → left 3"),
        ((1, (2, (3,), (4,)), (5,)), True, "height difference of exactly 1"),
        ((1, (2, (3, (4,))), (5, None, (6, None, (7,)))), False, "root ok, but children unbalanced"),
    ]
    for spec, want, desc in cases:
        H.CURRENT_CALL = f"check_balanced({desc})"
        expect(f(tree(spec)), want, H.CURRENT_CALL)


def check_validate_bst(m):
    f = need(m, "validate_bst")
    cases = [
        (SAMPLE, True, "sample BST"),
        (None, True, "empty tree"),
        ((5, (3,), (4,)), False, "right child smaller than root"),
        ((10, (5, None, (12,)), (15,)), False, "12 is in the LEFT subtree of 10 (the classic trap!)"),
        ((10, (5,), (15, (6,), (20,))), False, "6 is in the RIGHT subtree of 10"),
    ]
    for spec, want, desc in cases:
        H.CURRENT_CALL = f"validate_bst({desc})"
        expect(f(tree(spec)), want, H.CURRENT_CALL)


def _valid_order(order, projects, deps):
    if order is None or sorted(order) != sorted(projects):
        return False
    pos = {p: i for i, p in enumerate(order)}
    return all(pos[a] < pos[b] for a, b in deps)


def check_build_order(m):
    f = need(m, "build_order")
    projects = ["a", "b", "c", "d", "e", "f"]
    deps = [("a", "d"), ("f", "b"), ("b", "d"), ("f", "a"), ("d", "c")]
    H.CURRENT_CALL = f"build_order({projects}, {deps})"
    got = f(list(projects), list(deps))
    ensure(_valid_order(got, projects, deps), f"{H.CURRENT_CALL} returned {got!r}, which isn't a valid order.")
    H.CURRENT_CALL = "build_order(['a','b','c'], [('a','b'), ('b','c'), ('c','a')])  (a cycle)"
    expect(f(["a", "b", "c"], [("a", "b"), ("b", "c"), ("c", "a")]), None, H.CURRENT_CALL)
    H.CURRENT_CALL = "build_order(['x'], [])"
    expect(f(["x"], []), ["x"], H.CURRENT_CALL)


def check_first_common_ancestor(m):
    f = need(m, "first_common_ancestor")
    root = tree((1, (2, (4,), (5, (7,), (8,))), (3, None, (6,))))
    n2, n3 = root.left, root.right
    n4, n5 = n2.left, n2.right
    n7, n8 = n5.left, n5.right
    n6 = n3.right
    for p, q, want in [(n7, n8, n5), (n4, n8, n2), (n7, n6, root), (n2, n8, n2), (n4, n4, n4)]:
        H.CURRENT_CALL = f"first_common_ancestor(root, node {p.data}, node {q.data})"
        got = f(root, p, q)
        ensure(got is want, f"{H.CURRENT_CALL} should be node {want.data}, got {got!r}")


def check_paths_with_sum(m):
    f = need(m, "paths_with_sum")
    t = tree((10, (5, (3, (3,), (-2,)), (2, None, (1,))), (-3, None, (11,))))
    H.CURRENT_CALL = "paths_with_sum(tree, 8)"
    expect(f(t, 8), 3, H.CURRENT_CALL + "  (the 3 paths are 5→3, 5→2→1 and -3→11)")
    H.CURRENT_CALL = "paths_with_sum(None, 0)"
    expect(f(None, 0), 0, H.CURRENT_CALL)
    H.CURRENT_CALL = "paths_with_sum(1 → 1 → 1 chain, 2)"
    expect(f(tree((1, (1, (1,)))), 2), 2, H.CURRENT_CALL)
