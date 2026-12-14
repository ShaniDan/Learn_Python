import _helpers as H
from _helpers import Fail, call, need, test


def _is_stub_with_pass_first(f):
    import ast
    import inspect
    import textwrap
    try:
        node = ast.parse(textwrap.dedent(inspect.getsource(f))).body[0]
    except Exception:
        return False
    body = node.body[1:] if isinstance(node.body[0], ast.Expr) else node.body
    return bool(body) and isinstance(body[0], ast.Pass)


def check_safe_divide(m):
    f = need(m, "safe_divide")
    test(f, 10, 2, want=5.0)
    test(f, 1, 0, want=None)


def check_parse_number(m):
    f = need(m, "parse_number")
    test(f, "42", want=42)
    test(f, "3.5", want=3.5)
    test(f, "abc", want=None)


def check_get_or_default(m):
    f = need(m, "get_or_default")
    test(f, {"a": 1}, "a", 0, want=1)
    test(f, {"a": 1}, "b", 0, want=0)


def check_check_age(m):
    f = need(m, "check_age")
    test(f, 30, want=30)
    test(f, 0, want=0)
    test(f, 150, want=150)
    for bad in (-1, 151):
        try:
            call(f, bad)
        except ValueError:
            continue
        raise Fail(f"check_age({bad}) should raise ValueError, but it didn't.")


def check_buggy_count_negatives(m):
    f = need(m, "buggy_count_negatives")
    if _is_stub_with_pass_first(f):
        raise H.NotStarted
    test(f, [-1, -2, 3], want=2)
    test(f, [-5], want=1)
    test(f, [], want=0)


def check_buggy_average(m):
    f = need(m, "buggy_average")
    if _is_stub_with_pass_first(f):
        raise H.NotStarted
    test(f, [1, 2, 3, 4], want=2.5)
    test(f, [], want=0)
