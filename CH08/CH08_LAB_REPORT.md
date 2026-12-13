# Lab Report — Chapter 8: Balanced Trees

## Test Results

```
Tree A height: 4
Tree B height: 12
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12

AVL tree height after sorted insertion: 4

```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   If you were to use a binary search tree to guess a number out of 100 numbers, you would start by guessing a number that's somewhere in the middle, which corresponds to the root node. If you're told your guess is too low, you'll guess a higher number, corresponding to taking the right branch of the tree. If your guess is too high, you'll guess a lower number, moving left in the tree. This process repeats until you've guessed the correct number. This is a more efficient way of playing the guessing game than guessing all the numbers in order, because using a binary search tree means that every guess helps you to eliminate about half of the remaining options instead of just eliminating the one number you guess each turn.

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
   Searching the tree will be O(log n) as long as the height of the tree is log n, which occurs when the elements
   are evenly distributed between left and right branches (when the tree is balanced). If a tree is built from sorted
   input, each node is always added to the same side rather than an even mix of left and right, resulting in a tree of height n that is essentially just a linked list, with a search time O(n). This can be seen in the two trees created in this program. The first tree created using a list of 12 numbers had a height of 4, which is optimal, since 2^3 is 8 (can't fit all 12 numbers), and 2^4 is 16, so this is the shortest a binary search tree with 12 numbers can be. It required 3 search comparisons to find the largest value. Sorting the same list first resulted in a tree of height 12, which performs much worse, with 12 search comparisons required to find the largest value, essentially just traversing a linked list to reach the last entry.

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
   Balanced trees are a good structure for databases because they allow for fast searches. This is important since it takes time to find and retrieve data from the disk, and databases have a lot of data that needs to be searched and retrieved. The type of tree mentioned for this task in the textbook is called a B-tree, which has bigger nodes containing more data than a binary tree. This also helps reduce seek time by reading more data into memory in the process of each search and having it available in case it's needed later.