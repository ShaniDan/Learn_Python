# =============================================================================
#  LESSON 11 — Classes and objects
# =============================================================================
#  Why now? Linked lists, stacks, queues and trees (CtCI chapters 2–4) are
#  all built from small classes. The book's "Code Library" (PDF page 657)
#  shows Java versions — here you'll learn the Python way.
# =============================================================================


# --- 1. A class is a blueprint; an object is a thing built from it --------------------

class Dog:
    def __init__(self, name, age):      # __init__ runs when you create a Dog
        self.name = name                # self.name is an ATTRIBUTE: data stored on the object
        self.age = age

    def bark(self):                     # a METHOD: a function that belongs to the class
        return f"{self.name} says woof!"

    def birthday(self):
        self.age += 1                   # methods can change the object's data


rex = Dog("Rex", 3)                     # create an object (an "instance")
fido = Dog("Fido", 5)
print(rex.name, rex.age)                # Rex 3
print(fido.bark())                      # Fido says woof!
rex.birthday()
print(rex.age)                          # 4 — fido is unaffected

#  'self' = "this particular object". Python passes it automatically:
#  rex.bark() is really Dog.bark(rex).


# --- 2. __str__ / __repr__: how an object prints ---------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):            # lets you compare with ==
        return self.x == other.x and self.y == other.y

print(Point(1, 2))                      # Point(1, 2)  (without __repr__: <__main__.Point object at 0x...>)
print(Point(1, 2) == Point(1, 2))       # True


# --- 3. Objects that point to other objects  ← the key idea for chapters 2–4 ----------

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None                # will point to ANOTHER Node (or None)

a = Node("A")
b = Node("B")
c = Node("C")
a.next = b                              # A → B → C → None
b.next = c

current = a
while current is not None:              # walk the chain
    print(current.data)
    current = current.next
#  That's a linked list! Lesson 14 is all about it.


# --- 4. Inheritance (briefly) -------------------------------------------------------------------

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Cat(Animal):                      # Cat IS an Animal and gets its methods
    def speak(self):                    # ...but can override them
        return "meow"

print(Cat("Tom").name, Cat("Tom").speak())      # Tom meow


# =============================================================================
#  EXERCISES — fill in the methods (replace each  pass).
# =============================================================================

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Return width * height."""
        pass

    def perimeter(self):
        """Return the distance around the rectangle."""
        pass

    def is_square(self):
        """True if width == height."""
        pass


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Add amount to the balance. Raise ValueError if amount <= 0.
        Return the new balance."""
        pass

    def withdraw(self, amount):
        """Subtract amount. If there isn't enough money, raise ValueError and
        leave the balance unchanged. Return the new balance."""
        pass


class Counter:
    """Counts how many times each item was added.
        c = Counter()
        c.add("x"); c.add("x"); c.add("y")
        c.count("x") -> 2     c.count("z") -> 0     c.most_common() -> "x"
    Hint: store a dict in __init__ (self.counts = {})."""

    def __init__(self):
        pass

    def add(self, item):
        pass

    def count(self, item):
        pass

    def most_common(self):
        """Return the item with the highest count (None if nothing added)."""
        pass


class Node2:
    """Same as Node above. Don't change this class."""
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


def chain_to_list(head):
    """head is the first Node2 of a chain like  1 → 2 → 3 → None.
    Walk the chain and return a Python list of the data: [1, 2, 3].
    If head is None (empty chain), return []."""
    pass


def list_to_chain(values):
    """The reverse: given [1, 2, 3], build 1 → 2 → 3 out of Node2 objects and
    return the FIRST node (the "head"). Return None for an empty list.
    Hint: it's easiest to build from the back: loop over reversed(values)
    and do  head = Node2(v, head)."""
    pass
