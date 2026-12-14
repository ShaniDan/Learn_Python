# =============================================================================
#  LESSON 14 — CtCI Chapter 2: Linked Lists
# =============================================================================
#  📖 READ FIRST:   Chapter 2 intro + questions   PDF page 104
#  💡 HINTS:        PDF page 664+
#  ✅ SOLUTIONS:    PDF page 220
#
#  A linked list is a chain of nodes. Each node holds data and a pointer to
#  the next node. The last node points to None.
#
#      head
#       ↓
#     [ 3 | •]──→[ 7 | •]──→[ 1 | None]
#
#  vs. a Python list: no instant access by index (to reach item k you must
#  walk k steps — O(k)), but inserting/removing at a known node is O(1).
# =============================================================================


class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f"Node({self.data})"


def from_list(values):
    """Build a linked list from a Python list; return the head."""
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    """Turn a linked list into a Python list (handy for printing/testing)."""
    out = []
    while head:
        out.append(head.data)
        head = head.next
    return out


# --- Technique 1: walking the list --------------------------------------------------------

head = from_list([3, 7, 1])
current = head
while current is not None:
    print(current.data, end=" → ")
    current = current.next
print("None")


# --- Technique 2: deleting a node = make the previous node skip it -------------------------
#    prev.next = prev.next.next
#  A "dummy" node before the head avoids special cases when the head itself changes:

def remove_value(head, value):
    dummy = Node(None, head)
    prev = dummy
    while prev.next:
        if prev.next.data == value:
            prev.next = prev.next.next      # skip it
        else:
            prev = prev.next
    return dummy.next

print(to_list(remove_value(from_list([1, 2, 1, 3]), 1)))   # [2, 3]


# --- Technique 3: the "runner" (two pointers at different speeds) — book PDF page 105 -------
#  slow moves 1 step, fast moves 2. When fast hits the end, slow is in the middle.

def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.data

print(middle(from_list([1, 2, 3, 4, 5])))     # 3


# --- Technique 4: recursion ------------------------------------------------------------------
#  Many linked list problems have neat recursive solutions (lesson 18 goes deep).

def length_recursive(node):
    if node is None:
        return 0
    return 1 + length_recursive(node.next)


# =============================================================================
#  EXERCISES — every function receives the HEAD node (or None for empty).
#  Draw boxes and arrows on paper! Seriously, it's how everyone does this.
# =============================================================================

def length(head):
    """Warm-up: return the number of nodes (use a loop)."""
    pass


def reverse(head):
    """Warm-up (a classic!): reverse the list by re-pointing the .next
    arrows; return the NEW head. Use three variables: prev, current, nxt.
    1 → 2 → 3  becomes  3 → 2 → 1"""
    pass


def remove_dups(head):
    """2.1 Remove Dups — remove duplicate values from an unsorted list,
    keeping the first occurrence. Modify the list in place, return nothing.
    1 → 2 → 1 → 3 → 2   becomes   1 → 2 → 3
    Follow-up from the book: how would you do it with no extra buffer (no set)?"""
    pass


def kth_to_last(head, k):
    """2.2 Return Kth to Last — return the DATA of the kth-to-last node.
    k = 1 means the last node.   1 → 2 → 3 → 4, k=2  → 3
    Try the runner technique: move one pointer k steps ahead first."""
    pass


def delete_middle_node(node):
    """2.3 Delete Middle Node — you only get access to the node to delete
    (not the head!). It's never the first or last node. Delete it.
    Trick: you can't change the node before it... but you CAN copy the next
    node's data into this one, then skip the next node."""
    pass


def partition(head, x):
    """2.4 Partition — rearrange so all nodes with data < x come before all
    nodes with data >= x. Order inside each part doesn't matter. Return the
    new head.  Idea: build two separate lists ("before" and "after") and
    connect them at the end."""
    pass


def sum_lists(a, b):
    """2.5 Sum Lists — each list is a number with digits in REVERSE order
    (ones digit first). Return their sum as a new list in the same format.
    (7 → 1 → 6) + (5 → 9 → 2)  is 617 + 295 = 912  →  2 → 1 → 9
    Don't convert to int — add digit by digit with a carry, like on paper."""
    pass


def is_palindrome(head):
    """2.6 Palindrome — True if the list reads the same both ways.
    1 → 2 → 1  → True"""
    pass


def intersection(a, b):
    """2.7 Intersection — two lists may share nodes from some point on
    (same node OBJECTS, not just same values — compare with  is ).
    Return the first shared node, or None.
        a: 3 → 1 → 5 ↘
                       7 → 2 → 1
        b:     4 → 6 ↗
    Book idea: find both lengths, advance the longer one by the difference,
    then walk together until they meet."""
    pass


def loop_detection(head):
    """2.8 Loop Detection — if the list loops back on itself, return the node
    where the loop starts; otherwise None. (Use a set of visited nodes, or
    the book's fast/slow runner trick for O(1) space.)"""
    pass
