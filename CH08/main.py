"""
Lab: "Out of Balance" -- Binary Search Trees and Why Shape Matters
"""


class BSTNode:
    """A single node in a binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# ---------------------------------------------------------------------------
# PART 1: Build a working BST
# ---------------------------------------------------------------------------

def insert(root, value):
    """
    Recursively insert `value` into the BST rooted at `root`.
    Returns the (possibly new) root of this subtree.

    Reminder: this is the SAME recursion shape as the Chapter 3 recursion
    lab -- base case is an empty spot (None), recursive case is
    "go left or go right" depending on the comparison.
    """
    if isinstance(root,BSTNode):
        if value < root.value:
            root.left = insert(root.left, value)
        if value > root.value:
            root.right = insert(root.right, value)
        if value == root.value:
            pass
    else:
        root = BSTNode(value)
    return root


def search(root, value):
    """
    Search for `value` starting at `root`.
    Returns a tuple: (found, comparisons)
    
    In a BST, all the nodes on the left subtree of a given node will have a smaller value than the 
    parent node, and all the nodes on the right subtree will have a greater value than the parent node. 
    So instead of using array indices to narrow down which items you still need to check 
    and which have been ruled out, you can just continue stepping left or right to access the subtree 
    with all the remaining nodes that haven't been ruled out yet. If the value you're looking for is less 
    than the value of the node you're checking, it must be on the left subtree, and if it's greater, 
    it must be on the right subtree.
    """
    comparisons = 0
    found = False
    current = root

    while isinstance(current, BSTNode) and not found:
        comparisons += 1
        if value == current.value:
            found = True
        elif value < current.value:
            current = current.left
        elif value > current.value:
            current = current.right
    
    return (found, comparisons)


def height(root):
    """
    Return the height of the tree rooted at `root`.
    An empty tree (None) has height 0. A single node has height 1.
    """
    if root is None:
        return 0
    if root:
        return 1 + max(height(root.left), height(root.right))


def in_order(root, result=None):
    """
    In-order traversal (left, node, right). Returns a list of values in
    sorted order. This reuses the DFS pattern from the Chapter 7 lab.
    """
    if result is None:
        result = []

    if root.left is None and root.right is None: # base case, root is a leaf node
        return result + [root.value]

    if root.left: # recursive case, root has a left and/or right child:
        result = in_order(root.left, result)
    result = result + [root.value]
    if root.right:
        result = in_order(root.right, result)
    
    return result


# ---------------------------------------------------------------------------
# PART 2: Watch it degenerate (constructed counterexample)
# ---------------------------------------------------------------------------

def compare_bst_shapes():
    """
    Build TWO trees from the SAME twelve values:
      - Tree A: values inserted in the mixed order given below
      - Tree B: the SAME values, inserted in already-sorted order

    Print for both trees:
      - height
      - in-order traversal (these should come out IDENTICAL -- that's the point)
      - comparisons needed to search for the LARGEST value

    Tree B should end up looking like a linked list wearing a tree costume.
    """
    mixed_order = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
    sorted_order = sorted(mixed_order)
    largest_value = max(mixed_order)

    tree_a = None
    tree_b = None

    for v in mixed_order:
        tree_a = insert(tree_a, v)

    for v in sorted_order:
        tree_b = insert(tree_b, v)

    height_a = height(tree_a)
    height_b = height(tree_b)
    order_a = in_order(tree_a)
    order_b = in_order(tree_b)
    found_a, comparisons_a = search(tree_a, largest_value)
    found_b, comparisons_b = search(tree_b, largest_value)
    
    print("Tree A height:", height_a)
    print("Tree B height:", height_b)
    print("Tree A in-order:", order_a)
    print("Tree B in-order:", order_b)
    print("Tree A search comparisons for largest value:", comparisons_a)
    print("Tree B search comparisons for largest value:", comparisons_b)

    return (tree_a, tree_b)


# ---------------------------------------------------------------------------
# PART 3: Rotate to fix it
# ---------------------------------------------------------------------------

def balance_factor(node):
    """
    Return height(left subtree) - height(right subtree) for `node`.
    A balanced AVL node has a balance factor of -1, 0, or 1.
    """
    return height(node.left) - height(node.right)


def rotate_right(node):
    """
    Single RIGHT rotation (fixes the LL case).

    TODO: draw your own before/after diagram here as a comment, e.g.:
        Before:                After:
              node                pivot
             /                   /    \
          pivot                 A     node
         /    \                        /
        A      B                      B
    """
    pivot = node.left
    node.left = pivot.right
    pivot.right = node
    return pivot


def rotate_left(node):
    """
    Single LEFT rotation (fixes the RR case).

    TODO: draw your own before/after diagram here as a comment, e.g.:
        Before:            After:
          node                pivot
             \               /    \
             pivot          node   B
             /   \             \
            A     B              A
    """
    pivot = node.right
    node.right = pivot.left
    pivot.left = node
    return pivot

def rotate_left_right(node):
    """
    Double rotation for the LR case (pre-written for you):
    rotate node.left LEFT first, then rotate node RIGHT.
    """
    node.left = rotate_left(node.left)
    return rotate_right(node)


def rotate_right_left(node):
    """
    Double rotation for the RL case (pre-written for you):
    rotate node.right RIGHT first, then rotate node LEFT.
    """
    node.right = rotate_right(node.right)
    return rotate_left(node)


def avl_insert(root, value):
    """
    Insert `value` like a normal BST insert, then rebalance on the way
    back up using rotations so the tree's height stays close to log2(n).

    Scope for this lab: implement the LL and RR (single rotation) cases
    yourself; the LR and RL (double rotation) cases are already wired up
    above using rotate_left_right / rotate_right_left.
    """
    if isinstance(root, BSTNode): # recursive case: root exists, must traverse further to insert
        if value < root.value:
            root.left = avl_insert(root.left, value)
        if value > root.value:
            root.right = avl_insert(root.right, value)
        if value == root.value:
            pass

        b_factor = balance_factor(root)
        if b_factor > 1:
            if balance_factor(root.left) > 0:
                root = rotate_right(root)
            else:
                root = rotate_left_right(root)
        if b_factor < -1:
            if balance_factor(root.right) < 0:
                root = rotate_left(root)
            else:
                root = rotate_right_left(root)

    else: # base case: root does not exist, insert node here
        root = BSTNode(value)

    return root


def avl_demo():
    """
    Re-insert the SAME sorted values from Part 2 (the worst case for a
    plain BST) but this time using avl_insert instead of insert.
    Print the resulting height and compare it to Part 2's Tree B height.
    """
    sorted_order = sorted([50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65])
    avl_root = None

    for v in sorted_order:
        avl_root = avl_insert(avl_root, v)
    
    print("AVL tree height after sorted insertion:", height(avl_root))


# ---------------------------------------------------------------------------
# REFLECTION
# ---------------------------------------------------------------------------

def print_reflection():
    """
    Fill in the table below as comments, comparing search/insert cost for:
      - a sorted array
      - a linked list
      - a balanced BST
    Then explain, in a sentence or two, why a database stores its indexes
    as a tree rather than a sorted array.
    """
    # Sorted array   - search: O(log n)   insert: O(n)
    # Linked list    - search: O(n)       insert: O(1)
    # Balanced BST   - search: O(log n)   insert: O(log n)
    # Why does a database use a tree index instead of a sorted array?
    print("See comments above for the reflection table.")
    print("A database uses a tree index instead of sorted array to get faster insertions")

def main():
    print("=== PART 1: Basic BST operations ===")
    root = None
    starter_values = [50, 30, 70, 20, 40]
    for v in starter_values:
        root = insert(root, v)
    print(in_order(root))
    print(height(root))
    found, comparisons = search(root, 40)
    print(found)
    print(comparisons)

    print("=== PART 2: Same values, different insertion order ===")
    compare_bst_shapes()

    print("=== PART 3: AVL rotations fix the shape ===")
    avl_demo()

    print("=== REFLECTION ===")
    print_reflection()


if __name__ == "__main__":
    main()
