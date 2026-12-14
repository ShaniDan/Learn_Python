# Solutions for lesson 16 (CtCI Chapter 4). Compare with the book on PDF page 253.
from collections import deque


class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def in_order(node):
    if node is None:
        return []
    return in_order(node.left) + [node.data] + in_order(node.right)


def pre_order(node):
    if node is None:
        return []
    return [node.data] + pre_order(node.left) + pre_order(node.right)


def tree_height(node):
    if node is None:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))


def route_between_nodes(graph, start, end):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == end:
            return True
        for nxt in graph.get(node, []):
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return False


def minimal_tree(sorted_values):
    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        return TreeNode(sorted_values[mid], build(lo, mid - 1), build(mid + 1, hi))
    return build(0, len(sorted_values) - 1)


def list_of_depths(root):
    levels = []
    current = [root] if root else []
    while current:
        levels.append([n.data for n in current])
        current = [child for n in current for child in (n.left, n.right) if child]
    return levels


def check_balanced(root):
    # Returns height, or -1 as soon as anything is unbalanced (book's O(n) version).
    def height_or_fail(node):
        if node is None:
            return 0
        left = height_or_fail(node.left)
        if left == -1:
            return -1
        right = height_or_fail(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)
    return height_or_fail(root) != -1


def validate_bst(root, lo=None, hi=None):
    if root is None:
        return True
    if (lo is not None and root.data <= lo) or (hi is not None and root.data >= hi):
        return False
    return validate_bst(root.left, lo, root.data) and validate_bst(root.right, root.data, hi)


def build_order(projects, dependencies):
    incoming = {p: 0 for p in projects}
    children = {p: [] for p in projects}
    for a, b in dependencies:
        children[a].append(b)
        incoming[b] += 1
    ready = deque(p for p in projects if incoming[p] == 0)
    order = []
    while ready:
        p = ready.popleft()
        order.append(p)
        for c in children[p]:
            incoming[c] -= 1
            if incoming[c] == 0:
                ready.append(c)
    return order if len(order) == len(projects) else None


def first_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = first_common_ancestor(root.left, p, q)
    right = first_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right


def paths_with_sum(root, target):
    # Prefix-sum technique (book's optimized solution): O(n).
    counts = {0: 1}

    def walk(node, running):
        if node is None:
            return 0
        running += node.data
        total = counts.get(running - target, 0)
        counts[running] = counts.get(running, 0) + 1
        total += walk(node.left, running) + walk(node.right, running)
        counts[running] -= 1
        return total

    return walk(root, 0)
