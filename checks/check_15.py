import _helpers as H
from _helpers import Fail, expect, need, test


def _raises_index_error(fn, what):
    try:
        fn()
    except IndexError:
        return
    raise Fail(f"{what} on an empty stack should raise IndexError.")


def check_Stack(m):
    S = need(m, "Stack")
    H.CURRENT_CALL = "Stack operations"
    s = S()
    expect(s.is_empty(), True, "new Stack().is_empty()")
    s.push(1)
    s.push(2)
    s.push(3)
    expect(s.size(), 3, "size() after 3 pushes")
    expect(s.peek(), 3, "peek() after pushing 1, 2, 3")
    expect(s.pop(), 3, "pop()")
    expect(s.pop(), 2, "pop()")
    expect(s.is_empty(), False, "is_empty() with one item left")
    expect(s.pop(), 1, "pop()")
    _raises_index_error(s.pop, "pop()")
    _raises_index_error(s.peek, "peek()")


def check_balanced_brackets(m):
    f = need(m, "balanced_brackets")
    for s, want in [("([]{})", True), ("([)]", False), ("((", False), ("", True), ("a(b)c", True),
                    ("}", False), ("{[()()]}", True), ("())", False)]:
        test(f, s, want=want)


def check_MinStack(m):
    S = need(m, "MinStack")
    H.CURRENT_CALL = "MinStack operations"
    s = S()
    log = []
    for x in [5, 6, 3, 7, 3, 1]:
        s.push(x)
        log.append(f"push({x})")
    expect(s.min(), 1, " ; ".join(log) + " ; min()")
    for want_pop, want_min in [(1, 3), (3, 3), (7, 3), (3, 5), (6, 5)]:
        expect(s.pop(), want_pop, "pop()")
        expect(s.min(), want_min, f"min() after popping {want_pop}")
    s.pop()
    _raises_index_error(s.min, "min()")


def check_SetOfStacks(m):
    S = need(m, "SetOfStacks")
    H.CURRENT_CALL = "SetOfStacks(3) operations"
    s = S(3)
    for i in range(1, 8):
        s.push(i)
    expect(s.stacks_count(), 3, "stacks_count() after pushing 7 items with capacity 3")
    expect(s.pop(), 7, "pop()")
    expect(s.stacks_count(), 2, "stacks_count() after the last sub-stack became empty")
    expect(s.pop_at(0), 3, "pop_at(0)  (top of the first sub-stack [1, 2, 3])")
    expect(s.pop(), 6, "pop()")
    expect(s.pop(), 5, "pop()")
    expect(s.pop(), 4, "pop()")
    expect(s.pop(), 2, "pop()")
    expect(s.pop(), 1, "pop()")
    expect(s.stacks_count(), 0, "stacks_count() when empty")


def check_MyQueue(m):
    Q = need(m, "MyQueue")
    H.CURRENT_CALL = "MyQueue operations"
    q = Q()
    expect(q.is_empty(), True, "new MyQueue().is_empty()")
    for x in [1, 2, 3]:
        q.add(x)
    expect(q.peek(), 1, "peek() after adding 1, 2, 3")
    expect(q.remove(), 1, "remove()")
    q.add(4)
    expect(q.remove(), 2, "remove()")
    expect(q.remove(), 3, "remove()")
    expect(q.remove(), 4, "remove() (4 was added after the first remove)")
    expect(q.is_empty(), True, "is_empty() at the end")
    if hasattr(q, "stack_in") and not isinstance(q.stack_in, list):
        raise Fail("Keep stack_in / stack_out as plain Python lists.")


def check_sort_stack(m):
    f = need(m, "sort_stack")
    test(f, [3, 1, 4, 2], want=[4, 3, 2, 1])
    test(f, [], want=[])
    test(f, [5, 5, 1], want=[5, 5, 1])
    test(f, [1, 2, 3], want=[3, 2, 1])


def check_AnimalShelter(m):
    A = need(m, "AnimalShelter")
    H.CURRENT_CALL = "AnimalShelter operations"
    a = A()
    expect(a.dequeue_any(), None, "dequeue_any() on an empty shelter")
    for name, kind in [("Rex", "dog"), ("Tom", "cat"), ("Fido", "dog"), ("Kitty", "cat")]:
        a.enqueue(name, kind)
    expect(a.dequeue_cat(), "Tom", "dequeue_cat()")
    expect(a.dequeue_any(), "Rex", "dequeue_any()")
    expect(a.dequeue_any(), "Fido", "dequeue_any()")
    expect(a.dequeue_dog(), None, "dequeue_dog() with no dogs left")
    expect(a.dequeue_any(), "Kitty", "dequeue_any()")
