# =============================================================================
#  LESSON 16 — CtCI Chapter 4: Trees and Graphs
# =============================================================================
#  📖 READ FIRST:   Chapter 4 intro + questions   PDF page 112
#                   (the intro is long and VERY good — read all of it)
#  ✅ SOLUTIONS:    PDF page 253
#  📖 EXTRA:        Topological Sort, PDF page 644  (for 4.7 Build Order)
# =============================================================================

from collections import deque


# --- 1. Binary trees ----------------------------------------------------------------------
#  Each node has data and up to two children: left and right.
#
#            8
#          /   \
#         4     10
#        / \      \
#       2   6      20
#
#  BINARY SEARCH TREE (BST): for every node, everything in its LEFT subtree
#  is smaller (<=) and everything in its RIGHT subtree is bigger. ↑ That's a BST.

class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.data})"


root = TreeNode(8,
                TreeNode(4, TreeNode(2), TreeNode(6)),
                TreeNode(10, None, TreeNode(20)))


# --- 2. Traversals — recursion makes them tiny (book PDF page 113) -----------------------
#  in-order:   left, NODE, right   → for a BST, gives values in sorted order!
#  pre-order:  NODE, left, right
#  post-order: left, right, NODE

def print_in_order(node):
    if node is None:              # base case: empty tree, do nothing
        return
    print_in_order(node.left)
    print(node.data, end=" ")
    print_in_order(node.right)

print_in_order(root)              # 2 4 6 8 10 20
print()


# --- 3. Graphs ------------------------------------------------------------------------------
#  A graph is nodes connected by edges. In Python, store it as an
#  "adjacency list" — a dict from each node to a list of its neighbors:

graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": [],
}
#  (This is a DIRECTED graph: A → B doesn't mean B → A.)


# --- 4. DFS and BFS — the two ways to explore a graph (book PDF page 117) -----------------
#  DFS (depth-first): go deep down one path before backing up. Recursion / stack.
#  BFS (breadth-first): visit all neighbors first, then their neighbors. QUEUE.
#  ⚠️ Always keep a `visited` set, or cycles will loop forever.

def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node, end=" ")
    for nxt in graph[node]:
        if nxt not in visited:
            dfs(graph, nxt, visited)

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

dfs(graph, "A"); print()
bfs(graph, "A"); print()
#  BFS finds the SHORTEST path (fewest edges) in an unweighted graph.


# =============================================================================
#  EXERCISES — trees are made of TreeNode objects; None is an empty tree.
#  Almost every tree solution follows this shape:
#      def solve(node):
#          if node is None:  return <answer for empty tree>
#          left = solve(node.left)
#          right = solve(node.right)
#          return <combine node.data, left, right>
# =============================================================================

def in_order(node):
    """Return a list of values in in-order (left, node, right)."""
    pass


def pre_order(node):
    """Return a list of values in pre-order (node, left, right)."""
    pass


def tree_height(node):
    """Number of nodes on the longest path from root down to a leaf.
    Empty tree -> 0, single node -> 1."""
    pass


def route_between_nodes(graph, start, end):
    """4.1 Route Between Nodes — graph is a dict adjacency list (directed).
    True if there's a path from start to end. Use BFS or DFS with a visited set."""
    pass


def minimal_tree(sorted_values):
    """4.2 Minimal Tree — given a sorted list of unique numbers, build a BST
    with the smallest possible height. Return the root TreeNode (None if empty).
    Idea: the middle element is the root; recurse on the left half and right half."""
    pass


def list_of_depths(root):
    r"""4.3 List of Depths — return a list with one list per level, holding the
    values at that depth, left to right. (The book uses linked lists; we use
    Python lists.)
        8                 [[8],
       / \                 [4, 10],
      4   10       →       [2, 6, 20]]
     / \    \
    2   6    20
    Hint: BFS level by level."""
    pass


def check_balanced(root):
    """4.4 Check Balanced — a tree is balanced if, for EVERY node, the heights
    of its two subtrees differ by at most 1. Return True/False."""
    pass


def validate_bst(root):
    """4.5 Validate BST — True if the tree is a BST: every node's value is
    bigger than ALL values in its left subtree and smaller than ALL values in
    its right subtree. (Assume values are distinct.)
    ⚠️ Checking only node.left.data < node.data < node.right.data is NOT
    enough! Pass down a (min, max) allowed range instead."""
    pass


def build_order(projects, dependencies):
    """4.7 Build Order — projects is a list of names; dependencies is a list of
    (a, b) pairs meaning "b depends on a" (a must be built first).
    Return a list of all projects in a valid build order, or None if
    impossible (there's a cycle).
    projects  = ["a", "b", "c", "d", "e", "f"]
    deps      = [("a","d"), ("f","b"), ("b","d"), ("f","a"), ("d","c")]
    one valid answer: ["e", "f", "a", "b", "d", "c"]
    Hint (topological sort): count each project's incoming deps; repeatedly
    take projects with 0 remaining deps."""
    pass


def first_common_ancestor(root, p, q):
    """4.8 First Common Ancestor — p and q are TreeNode objects somewhere in
    the tree (NOT necessarily a BST). Return the lowest node that has both p
    and q in its subtree (a node counts as its own descendant).
    Recursive idea: if root is None or root is p or root is q: return root.
    Search left and right; if both find something, root is the answer."""
    pass


def paths_with_sum(root, target):
    """4.12 Paths with Sum — count the downward paths (start at any node, go
    only to children, end at any node) whose values add up to target."""
    pass
