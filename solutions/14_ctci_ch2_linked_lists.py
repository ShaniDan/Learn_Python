# Solutions for lesson 14 (CtCI Chapter 2). Compare with the book on PDF page 220.

class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


def length(head):
    n = 0
    while head:
        n += 1
        head = head.next
    return n


def reverse(head):
    prev = None
    current = head
    while current:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def remove_dups(head):
    seen = set()
    prev = None
    current = head
    while current:
        if current.data in seen:
            prev.next = current.next          # skip current
        else:
            seen.add(current.data)
            prev = current
        current = current.next


def kth_to_last(head, k):
    lead = trail = head
    for _ in range(k):
        lead = lead.next
    while lead:
        lead = lead.next
        trail = trail.next
    return trail.data


def delete_middle_node(node):
    node.data = node.next.data
    node.next = node.next.next


def partition(head, x):
    before = before_tail = Node(None)    # dummy heads
    after = after_tail = Node(None)
    while head:
        if head.data < x:
            before_tail.next = head
            before_tail = head
        else:
            after_tail.next = head
            after_tail = head
        head = head.next
    after_tail.next = None
    before_tail.next = after.next
    return before.next


def sum_lists(a, b):
    dummy = tail = Node(None)
    carry = 0
    while a or b or carry:
        total = carry
        if a:
            total += a.data
            a = a.next
        if b:
            total += b.data
            b = b.next
        tail.next = Node(total % 10)
        tail = tail.next
        carry = total // 10
    return dummy.next


def is_palindrome(head):
    # Runner technique + a stack for the first half.
    stack = []
    slow = fast = head
    while fast and fast.next:
        stack.append(slow.data)
        slow = slow.next
        fast = fast.next.next
    if fast:                      # odd length: skip the middle
        slow = slow.next
    while slow:
        if stack.pop() != slow.data:
            return False
        slow = slow.next
    return True


def intersection(a, b):
    len_a, len_b = length(a), length(b)
    if len_a < len_b:
        a, b, len_a, len_b = b, a, len_b, len_a
    for _ in range(len_a - len_b):
        a = a.next
    while a and b:
        if a is b:
            return a
        a, b = a.next, b.next
    return None


def loop_detection(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:          # they met inside the loop
            break
    else:
        return None
    slow = head                   # the book's proof: the start is equally far from both
    while slow is not fast:
        slow = slow.next
        fast = fast.next
    return slow
