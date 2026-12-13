"""
Lab: Rooted & Compressed - Tree Traversal and Huffman Coding
COSC 2436 - Chapter 7
"""

from collections import deque
import heapq


# ---------------------------------------------------------------------------
# PART 1: File directory traversal (BFS vs DFS)
# ---------------------------------------------------------------------------

class DirNode:
    """A simple directory/file node used to build a tree (no real filesystem
    access is used here - this is a hardcoded tree so the lab is portable)."""

    def __init__(self, name, children=None):
        self.name = name
        # children is a list of DirNode objects (an empty list means a 'file')
        self.children = children if children is not None else []


def build_sample_directory():
    """Builds a small, hardcoded nested directory tree (>= 10 nodes) so
    students can compare BFS vs DFS traversal order without needing real
    files on disk."""
    # Leaf 'files'
    file1 = DirNode("notes.txt")
    file2 = DirNode("todo.txt")
    file3 = DirNode("photo.png")
    file4 = DirNode("song.mp3")
    file5 = DirNode("draft.docx")
    file6 = DirNode("index.html")
    file7 = DirNode("style.css")

    # Sub-folders
    docs = DirNode("docs", [file1, file2, file5])
    media = DirNode("media", [file3, file4])
    web = DirNode("web", [file6, file7])

    # Root (11 nodes total)
    root = DirNode("root", [docs, media, web])
    return root


def print_names_bfs(start_dir):
    """
    Print every node name in the tree using BREADTH-FIRST traversal.
    Use a deque and the book's queue/popleft pattern

    NOTE: No 'searched' set is required here (unlike the Chapter 6
    mango-seller graph).
    """
    queue = deque([start_dir])  # starter queue - build the loop below

    while queue:
        current = queue.popleft()
        print(current.name)
        if current.children:
            for child in current.children:
                queue.append(child)


def print_names_dfs(start_dir):
    """
    Print every node name in the tree using DEPTH-FIRST traversal.
    This should be RECURSIVE and needs no queue.
    """
    print(start_dir.name)
    if start_dir.children:
        for child in start_dir.children:
            print_names_dfs(child)


# ---------------------------------------------------------------------------
# PART 2: DFS fails at shortest path - counterexample
# ---------------------------------------------------------------------------

class TreeNode:
    """A binary tree node used for the mango-seller style counterexample."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_mango_tree():
    """
    Builds a small, hardcoded binary tree mirroring the book's diagram:
      - 'target' appears 3 levels deep on the LEFT branch
      - 'target' appears 1 level deep on the RIGHT branch
    DFS (which dives left first) will incorrectly return the farther
    target; BFS should correctly return the closer one.
    """
    # Left branch: root -> left -> left -> left = target (depth 3)
    left_leaf = TreeNode("target")
    left_level2 = TreeNode("L2", left=left_leaf)
    left_level1 = TreeNode("L1", left=left_level2)

    # Right branch: root -> right = target (depth 1)
    right_leaf = TreeNode("target")

    root = TreeNode("root", left=left_level1, right=right_leaf)
    return root


def dfs_search(root, target):
    """
    Depth-first search: recursively dive down the LEFT branch first,
    then the right, and return the FIRST node whose value == target
    that is found. Return None if not found.
    """
    if root.value == target:
        return root
    if root.left:
        result = dfs_search(root.left, target)
        if result:
            return result
    if root.right:
        result = dfs_search(root.right, target)
        if result:
            return result
    
    return None 


def bfs_search(root, target):
    """
    Breadth-first search: use a queue (deque) to explore level by level
    and return the FIRST node whose value == target found at the
    shallowest depth. Return None if not found.
    """
    queue = deque([root]) if root is not None else deque()  # starter queue
    
    while queue:
        current = queue.popleft()
        if current.value == target:
            return current
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    
    return None


# ---------------------------------------------------------------------------
# PART 3: Mini Huffman coding
# ---------------------------------------------------------------------------

class HuffmanNode:
    """A node in the Huffman tree. Leaf nodes hold a character; internal
    nodes hold only a combined frequency and two children."""

    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        # Needed so heapq can order HuffmanNode objects by frequency.
        return self.freq < other.freq


def count_frequencies(text):
    """
    Count how many times each character appears in text.
    Return a dict like {'a': 3, 'b': 1, ...}.
    """
    freq_dict = {}
    for ch in text:
        if ch in freq_dict:
            freq_dict[ch] += 1
        else:
            freq_dict[ch] = 1
    return freq_dict


def build_huffman_tree(freq_dict):
    """
    Build a Huffman tree from a frequency dictionary using the greedy
    approach with a heapq priority queue:
        1. Push a HuffmanNode(freq, char) for every character.
        2. While more than one node remains in the heap:
             - pop the two lowest-frequency nodes
             - combine them into a new internal node
               (freq = sum of the two, char=None, left=one, right=other)
             - push the new node back onto the heap
        3. Return the single remaining node (the tree root).
    """
    heap = [HuffmanNode(freq_dict[ch],ch) for ch in freq_dict] 
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap) 
        combined = HuffmanNode(left.freq + right.freq, None, left, right)
        heapq.heappush(heap, combined)

    return heap[0]

def generate_codes(root):
    """
    Walk the Huffman tree (left = '0', right = '1') to build a code table.
    Return a dict like {'a': '01', 'b': '1', ...}.
    Hint: a recursive helper that carries the 'path so far' as a string
    works well here.
    """
    def get_paths(node, path=""):
        if node.char is not None:
            codes[node.char] = path
        if node.left:
            get_paths(node.left, path + '0')
        if node.right:
            get_paths(node.right, path + '1')

    codes = {}
    get_paths(root)
    return codes


def huffman_encode(text, codes):
    """
    Encode text into a single bitstring using the code table produced by
    generate_codes.
    """
    encoded = ""
    for ch in text:
        code = codes[ch]
        encoded = encoded + code
    
    return encoded


def huffman_decode(encoded, root):
    """
    Decode a bitstring by walking the Huffman tree one bit at a time,
    starting over at the root each time a leaf is reached ('read like a
    tape').
    """
    decoded = ""
    node = root

    for ch in encoded:
        if ch == '0':
            node = node.left
        if ch == '1':
            node = node.right
        if node.char is not None:
            decoded = decoded + node.char
            node = root
    
    return decoded


# ---------------------------------------------------------------------------
# Entry point - deterministic, hardcoded scaffolding (no file I/O, no random)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # ---- Part 1 ----
    print("Part 1: Directory traversal")
    sample_root = build_sample_directory()

    print("BFS order:")
    print_names_bfs(sample_root)

    print("DFS order:")
    print_names_dfs(sample_root)

    '''
    BFS keeps a queue of nodes that still need to be visited, visiting nodes in the order they've been added 
    to the queue, and child nodes are added to the queue whenever the parent node is visited. This means that 
    nodes of the same depth are all added to the queue before any nodes of greater depth, so they're visited 
    in that order as well.

    DFS uses the call stack to keep track of what still needs to be visited. Whenever a node is checked, its
    child nodes are checked immediately rather than being added to a queue. This means that rather than checking
    all nodes of the same depth before checking those nodes' children, DFS checks a node and all its children
    before returning to the other nodes of the same depth.

    No searched set was needed in this assignment because trees, by definition, have no cycles. There is only
    one path to each node, so you can be sure that the node you're visiting hasn't been searched before. 
    You don't have to keep a searched list to avoid an infinite loop, since these happen due to cycles.
    '''

    # ---- Part 2 ----
    print("Part 2: DFS vs BFS shortest path counterexample")
    mango_root = build_mango_tree()

    dfs_result = dfs_search(mango_root, "target")
    bfs_result = bfs_search(mango_root, "target")

    print("DFS found target node:")
    print(dfs_result)
    print("BFS found target node:")
    print(bfs_result)

    # ---- Part 3 ----
    print("Part 3: Mini Huffman coding")
    sample_text = "huffman coding builds trees from frequencies"

    freqs = count_frequencies(sample_text)
    print("Character frequencies:")
    print(freqs)

    huffman_root = build_huffman_tree(freqs)
    codes = generate_codes(huffman_root)
    print("Code table:")
    print(codes)

    encoded_text = huffman_encode(sample_text, codes)
    print("Encoded bitstring:")
    print(encoded_text)

    decoded_text = huffman_decode(encoded_text, huffman_root)
    print("Decoded text:")
    print(decoded_text)

    print("Round trip matches original:")
    print(decoded_text == sample_text)

    # Reflection: compare compressed size to fixed-width baseline
    fixed_width_bits = 8 * len(sample_text)
    compressed_bits = len(encoded_text)
    print("Fixed-width bit count (8 times length of string):")
    print(fixed_width_bits)
    print("Compressed bit count:")
    print(compressed_bits)

    '''
    A character's Huffman code tells us the path taken from the root to that character's node. One bit tells us
    one step in the path, whether to move to the right or left child. This means that the length of the path
    from the root to the character's node is the number of bits required to specify that character.

    Because the nodes with the lowest frequency are combined to be children of the same parent node
    until all nodes branch from one common root, nodes of the same depth have frequencies / combined frequencies
    similar in size. The least frequent characters have the longest paths from the root, and the most frequent
    characters have the shortest paths from the root.

    The amount of space saved by reducing the length of a character's code is proportional to the number of times
    that character is used. Having a 3-bit code for a letter that's used once only reduces the size of the text
    by 5 bits compared to using the 8-bit fixed width codes, but having a 3-bit code for a letter that's used five
    times in the text reduces the size of the text by 25 bits. Prioritizing frequently used characters means you 
    can significantly reduce the amount of bits required to store the same amount of information compared to using 
    fixed-width codes for each character.
    '''
