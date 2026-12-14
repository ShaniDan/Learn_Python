# =============================================================================
#  LESSON 15 — CtCI Chapter 3: Stacks and Queues
# =============================================================================
#  📖 READ FIRST:   Chapter 3 intro + questions   PDF page 108
#  ✅ SOLUTIONS:    PDF page 239
#
#  STACK = LIFO (Last In, First Out) — like a stack of plates.
#      push(x) puts on top, pop() takes from the top, peek() looks at the top.
#  QUEUE = FIFO (First In, First Out) — like a line at a shop.
#      add(x) joins at the back, remove() takes from the front.
# =============================================================================

from collections import deque


# --- 1. A Python list IS a great stack ---------------------------------------------------

stack = []
stack.append(1)        # push
stack.append(2)
stack.append(3)
print(stack[-1])       # peek → 3
print(stack.pop())     # pop  → 3
print(stack)           # [1, 2]
print(len(stack) == 0) # is_empty → False


# --- 2. Use deque for queues (list.pop(0) is O(n) — lesson 12!) --------------------------

queue = deque()
queue.append("a")      # add to the back
queue.append("b")
print(queue.popleft()) # remove from the front → a   (O(1))
print(queue[0])        # peek → b


# --- 3. Where stacks show up --------------------------------------------------------------
#   • undo history, browser back button
#   • matching brackets  (exercise below)
#   • turning recursion into a loop (lesson 18)
#   • depth-first search  (lesson 16)
#  Where queues show up:
#   • breadth-first search (lesson 16), task scheduling, buffering


# =============================================================================
#  EXERCISES
# =============================================================================

class Stack:
    """Build your own stack on top of a Python list.
    pop() and peek() on an empty stack should raise IndexError."""

    def __init__(self):
        self.items = []

    def push(self, item):
        pass

    def pop(self):
        pass

    def peek(self):
        pass

    def is_empty(self):
        pass

    def size(self):
        pass


def balanced_brackets(s):
    """Classic stack problem (not in the book, but asked everywhere):
    True if every ( [ { has a matching closer in the right order.
    "([]{})" -> True     "([)]" -> False     "((" -> False
    Ignore any other characters."""
    pass


class MinStack:
    """3.2 Stack Min — a stack whose min() returns the smallest item, and
    push, pop and min are ALL O(1). (Hint: also remember the min at the
    time each item was pushed.)  pop/min on an empty stack: raise IndexError."""

    def __init__(self):
        pass

    def push(self, item):
        pass

    def pop(self):
        pass

    def min(self):
        pass


class SetOfStacks:
    """3.3 Stack of Plates — behaves like ONE stack, but internally uses a
    list of stacks, each holding at most `capacity` items. When one fills
    up, start a new one; when one becomes empty, remove it.
    Follow-up: pop_at(index) pops from a specific sub-stack.
    (stacks_count() lets the checker see how many sub-stacks you have.)"""

    def __init__(self, capacity):
        self.capacity = capacity
        self.stacks = []

    def push(self, item):
        pass

    def pop(self):
        pass

    def pop_at(self, index):
        pass

    def stacks_count(self):
        pass


class MyQueue:
    """3.4 Queue via Stacks — a FIFO queue using only two Python lists used as
    stacks (only append / pop() from the end / [-1]). Hint: one stack for
    new items, one for items ready to leave; move items across only when the
    'out' stack is empty."""

    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def add(self, item):
        pass

    def remove(self):
        pass

    def peek(self):
        pass

    def is_empty(self):
        pass


def sort_stack(stack):
    """3.5 Sort Stack — stack is a Python list where the END is the top.
    Return a new stack (list) sorted so the SMALLEST item is on top
    (i.e. at the end). You may use only ONE extra stack as temporary
    storage — no sorted()!
    sort_stack([3, 1, 4, 2]) -> [4, 3, 2, 1]   (1 is on top)"""
    pass


class AnimalShelter:
    """3.6 Animal Shelter — first-in-first-out shelter with dogs and cats.
    enqueue(name, kind) with kind "dog" or "cat".
    dequeue_any() returns the name of the oldest animal of either kind;
    dequeue_dog() / dequeue_cat() the oldest of that kind. Return None if
    there's nothing to give. Hint: two deques + an arrival counter."""

    def __init__(self):
        pass

    def enqueue(self, name, kind):
        pass

    def dequeue_any(self):
        pass

    def dequeue_dog(self):
        pass

    def dequeue_cat(self):
        pass
