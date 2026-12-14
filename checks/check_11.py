import _helpers as H
from _helpers import Fail, build_list, ensure, expect, list_values, need, test


def check_Rectangle(m):
    R = need(m, "Rectangle")
    H.CURRENT_CALL = "Rectangle(3, 4)"
    r = R(3, 4)
    expect(r.area(), 12, "Rectangle(3, 4).area()")
    expect(r.perimeter(), 14, "Rectangle(3, 4).perimeter()")
    expect(r.is_square(), False, "Rectangle(3, 4).is_square()")
    expect(R(5, 5).is_square(), True, "Rectangle(5, 5).is_square()")


def check_BankAccount(m):
    B = need(m, "BankAccount")
    H.CURRENT_CALL = "BankAccount('Ann', 100)"
    acct = B("Ann", 100)
    expect(acct.deposit(50), 150, "deposit(50) on a balance of 100")
    expect(acct.withdraw(30), 120, "withdraw(30) on a balance of 150")
    for action, amt in [("withdraw", 1000), ("deposit", 0), ("deposit", -5)]:
        try:
            getattr(acct, action)(amt)
        except ValueError:
            pass
        else:
            raise Fail(f"{action}({amt}) should raise ValueError")
    expect(acct.balance, 120, "balance after the failed operations (should be unchanged)")


def check_Counter(m):
    C = need(m, "Counter")
    H.CURRENT_CALL = "Counter()"
    c = C()
    expect(c.most_common(), None, "most_common() on an empty Counter")
    for item in ["x", "y", "x"]:
        c.add(item)
    expect(c.count("x"), 2, "count('x') after adding x, y, x")
    expect(c.count("z"), 0, "count('z') (never added)")
    expect(c.most_common(), "x", "most_common()")
    c2 = C()
    expect(c2.count("x"), 0, "a NEW Counter's count('x') — (are two Counters sharing one dict?)")


def check_chain_to_list(m):
    f = need(m, "chain_to_list")
    H.CURRENT_CALL = "chain_to_list(1 → 2 → 3)"
    expect(f(build_list([1, 2, 3])), [1, 2, 3], "chain_to_list(1 → 2 → 3)")
    expect(f(None), [], "chain_to_list(None)")


def check_list_to_chain(m):
    f = need(m, "list_to_chain")
    head = H.call(f, [1, 2, 3])
    ensure(head is not None and hasattr(head, "data"), "list_to_chain([1, 2, 3]) should return the first node.")
    expect(list_values(head), [1, 2, 3], "values in the chain returned by list_to_chain([1, 2, 3])")
    test(f, [], want=None)
