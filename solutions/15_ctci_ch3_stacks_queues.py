# Solutions for lesson 15 (CtCI Chapter 3). Compare with the book on PDF page 239.
from collections import deque


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("peek at empty stack")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


def balanced_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


class MinStack:
    def __init__(self):
        self.items = []          # (value, min_so_far) pairs

    def push(self, item):
        current_min = min(item, self.items[-1][1]) if self.items else item
        self.items.append((item, current_min))

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()[0]

    def min(self):
        if not self.items:
            raise IndexError("min of empty stack")
        return self.items[-1][1]


class SetOfStacks:
    def __init__(self, capacity):
        self.capacity = capacity
        self.stacks = []

    def push(self, item):
        if not self.stacks or len(self.stacks[-1]) == self.capacity:
            self.stacks.append([])
        self.stacks[-1].append(item)

    def pop(self):
        return self.pop_at(len(self.stacks) - 1)

    def pop_at(self, index):
        if not self.stacks:
            raise IndexError("pop from empty stack")
        item = self.stacks[index].pop()
        if not self.stacks[index]:
            del self.stacks[index]
        return item

    def stacks_count(self):
        return len(self.stacks)


class MyQueue:
    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def _shift(self):
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())

    def add(self, item):
        self.stack_in.append(item)

    def remove(self):
        self._shift()
        return self.stack_out.pop()

    def peek(self):
        self._shift()
        return self.stack_out[-1]

    def is_empty(self):
        return not self.stack_in and not self.stack_out


def sort_stack(stack):
    stack = list(stack)
    result = []                     # the one extra stack; largest at the bottom
    while stack:
        tmp = stack.pop()
        while result and result[-1] < tmp:
            stack.append(result.pop())
        result.append(tmp)
    return result


class AnimalShelter:
    def __init__(self):
        self.dogs = deque()
        self.cats = deque()
        self.order = 0

    def enqueue(self, name, kind):
        self.order += 1
        (self.dogs if kind == "dog" else self.cats).append((self.order, name))

    def dequeue_any(self):
        if not self.dogs:
            return self.dequeue_cat()
        if not self.cats:
            return self.dequeue_dog()
        return self.dequeue_dog() if self.dogs[0][0] < self.cats[0][0] else self.dequeue_cat()

    def dequeue_dog(self):
        return self.dogs.popleft()[1] if self.dogs else None

    def dequeue_cat(self):
        return self.cats.popleft()[1] if self.cats else None
