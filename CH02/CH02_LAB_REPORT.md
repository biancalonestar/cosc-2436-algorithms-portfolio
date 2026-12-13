# Lab Report — Chapter 2: Selection Sort

## Test Results

```
3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   Imagine you're trying to sort your books in alphabetical order by author. If you use selection
   sort to do this, you'd line up all your books and look through them in the order they're currently in, 
   until you determine which of them goes first in alphabetical order. You remove the book and put it 
   on the shelf. You repeat this process with the remaining books until no more books are left to sort, 
   and they're all on your shelf in alphabetical order.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   Selection sort does more than twice the work when the list is doubled in size. This is because selection
   sort has a time complexity of O(n^2), because for every element that needs to be sorted, you have to do 
   a pass of looking at all the remaining unsorted elements to find which one goes next in the sorted list. 

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
   With an array, the cost of accessing an element is O(1), and with a linked list, it's O(n).The 
   functions in this program rely on being able to directly access elements with their index, rather
   than having to sequentially step through a linked list to access them. In order to find the smallest
   element, find_smallest looks at every element and saves the index of the smallest one. Selection_sort
   accesses the element at this index, removes it from the list of unsorted elements, and adds it to the
   sorted list. Unlike arrays, linked lists don't have random access to elements. With a linked list, you
   have to step through the list to access an element, which would make it inefficient to compare all the
   elements and then return to the element that turned out to have the smallest value, especially as the
   number of elements in the list increases.
