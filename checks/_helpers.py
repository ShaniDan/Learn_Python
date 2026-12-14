"""Shared tools used by the check files. You don't need to edit (or read) this."""
import ast
import contextlib
import copy
import inspect
import signal
import textwrap

CURRENT_CALL = None


class NotStarted(Exception):
    """The exercise still has `pass` / `...` in it."""


class Fail(Exception):
    """The exercise gave a wrong answer."""


class TooSlow(Exception):
    pass


def _body_is_stub(node):
    body = node.body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    if len(body) != 1:
        return False
    b = body[0]
    return isinstance(b, ast.Pass) or (
        isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant) and b.value.value is Ellipsis)


def _is_stub(obj):
    try:
        tree = ast.parse(textwrap.dedent(inspect.getsource(obj)))
    except (OSError, TypeError, SyntaxError):
        return False
    node = tree.body[0]
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return _body_is_stub(node)
    if isinstance(node, ast.ClassDef):
        methods = [n for n in node.body if isinstance(n, ast.FunctionDef) and n.name != "__init__"]
        return bool(methods) and all(_body_is_stub(m) for m in methods)
    return False


def need(m, name):
    """Fetch `name` from the learner's module, or report it as not started."""
    if not hasattr(m, name):
        raise Fail(f"I can't find `{name}` in your file. Did you rename or delete it?")
    value = getattr(m, name)
    if value is Ellipsis:
        raise NotStarted
    if (inspect.isfunction(value) or inspect.isclass(value)) and _is_stub(value):
        raise NotStarted
    return value


def show(value):
    r = repr(value)
    return r if len(r) <= 120 else r[:117] + "..."


def same(actual, expected):
    if isinstance(actual, bool) != isinstance(expected, bool):
        return False
    if isinstance(expected, float) and isinstance(actual, (int, float)):
        return abs(actual - expected) < 1e-6
    return actual == expected


def expect(actual, expected, what):
    if not same(actual, expected):
        hint = ""
        if actual is None and expected is not None:
            hint = "\n(You returned None — did you forget to `return` your answer?)"
        elif actual is not None and type(actual) is not type(expected) and str(actual) == str(expected):
            hint = (f"\n(Close! But yours is a {type(actual).__name__} and the answer is a "
                    f"{type(expected).__name__} — check your quotes / conversions.)")
        raise Fail(f"{what}\n   expected: {show(expected)}\n   got:      {show(actual)}{hint}")


def call(f, *args):
    """Call the learner's function on copies of args, remembering the call for error messages."""
    global CURRENT_CALL
    name = getattr(f, "__name__", "function")
    CURRENT_CALL = f"{name}({', '.join(show(a) for a in args)})"
    return f(*copy.deepcopy(args))


def call_raw(f, *args):
    """Like call(), but passes the real objects (for exercises that modify their input in place)."""
    global CURRENT_CALL
    name = getattr(f, "__name__", "function")
    CURRENT_CALL = f"{name}({', '.join(show(a) for a in args)})"
    return f(*args)


def test(f, *args, want):
    """test(is_even, 4, want=True)  -> checks is_even(4) == True"""
    got = call(f, *args)
    expect(got, want, f"{CURRENT_CALL}")


def var(m, name, want):
    value = need(m, name)
    expect(value, want, f"The variable `{name}`")


def ensure(condition, message):
    if not condition:
        raise Fail(message)


@contextlib.contextmanager
def time_limit(seconds, what):
    if not hasattr(signal, "SIGALRM"):
        yield
        return

    def handler(signum, frame):
        raise TooSlow(f"{what} took longer than {seconds}s — your solution is correct-ish but too slow.\n"
                      "Think about the Big O of your approach (see lesson 12).")

    old = signal.signal(signal.SIGALRM, handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)


# ---- linked list / tree helpers (duck-typed: any object with .data/.next or .data/.left/.right) ----

class LLNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


def build_list(values):
    head = None
    for v in reversed(values):
        head = LLNode(v, head)
    return head


def list_values(head, limit=10_000):
    out = []
    while head is not None:
        out.append(head.data)
        head = head.next
        if len(out) > limit:
            raise Fail("Your linked list seems to loop forever (a node points back into the list).")
    return out


class TNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def tree(spec):
    """tree((2, (1,), (3,))) -> root 2 with children 1 and 3. None means empty."""
    if spec is None:
        return None
    if not isinstance(spec, tuple):
        return TNode(spec)
    data = spec[0]
    left = tree(spec[1]) if len(spec) > 1 else None
    right = tree(spec[2]) if len(spec) > 2 else None
    return TNode(data, left, right)


def inorder(root):
    return [] if root is None else inorder(root.left) + [root.data] + inorder(root.right)


def height(root):
    return 0 if root is None else 1 + max(height(root.left), height(root.right))
