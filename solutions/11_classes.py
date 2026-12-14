# Solutions for lesson 11.

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance


class Counter:
    def __init__(self):
        self.counts = {}

    def add(self, item):
        self.counts[item] = self.counts.get(item, 0) + 1

    def count(self, item):
        return self.counts.get(item, 0)

    def most_common(self):
        if not self.counts:
            return None
        return max(self.counts, key=self.counts.get)


class Node2:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


def chain_to_list(head):
    out = []
    while head is not None:
        out.append(head.data)
        head = head.next
    return out


def list_to_chain(values):
    head = None
    for v in reversed(values):
        head = Node2(v, head)
    return head
