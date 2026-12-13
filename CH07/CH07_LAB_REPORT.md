# Lab Report — Chapter 7: Trees and Huffman Coding


## Test Results

```
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css

Encoded bitstring:
00001100111111111101111110101100011000100110010110111000000001111100110011101111000001010100111011010000100101010011111110000011101110111111100001011101110010101100000111010101010
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179

```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   If you were to look through your files for a specific photo using BFS, you'd start at the root and look at all
   the photos in each folder, and you'd wait to check inside any subfolders until you've checked every folder. You
   would repeat this process until you find the photo or have no other folders left to check. If you were to use DFS,
   you'd start at the root, pick a folder, look at all the photos in it, then look inside all its subfolders, until
   you've checked all its contents. Then you'd check the next folder in the root, until you find the photo or have
   no other folders left to check.

2. **Why do frequent letters get shorter codes? Use your own code table.**
   A character's Huffman code tells us the path taken from the root to that character's node. One bit tells us
   one step in the path, whether to move to the right or left child. This means that the length of the path
   from the root to the character's node is the number of bits required to specify that character.
   Because the nodes with the lowest frequency are combined to be children of the same parent node
   until all nodes branch from one common root, nodes of the same depth have frequencies / combined frequencies
   similar in size. The least frequent characters have the longest paths from the root, and the most frequent
   characters have the shortest paths from the root.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
   Huffman trees ensure that no code is the prefix of another code. To decode a stream of bits, you walk down the
   Huffman tree, going left for a 0 and right for a 1 until you reach a leaf node, where you get a letter. Letters
   are only on leaf nodes, so it's impossible to reach a letter and be uncertain whether to take that letter or to
   keep traversing the tree.