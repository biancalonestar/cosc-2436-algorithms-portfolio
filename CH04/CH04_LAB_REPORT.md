# Lab Report — Chapter 4: Quicksort

## Test Results

```
shape             strategy    result            
------------------------------------------------
unsorted          first       0.001110 s        
unsorted          random      0.001327 s        
sorted            first       RecursionError    
sorted            random      0.001485 s        
reverse sorted    first       RecursionError    
reverse sorted    random      0.001494 s

```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   If you were to drop a research paper on the way to turn it in and decided to use quicksort
   to put the pages back in the correct order, you'd first pick a random page to be your pivot.
   Then, you'd make two piles, one with all the pages that come before that one (page number < pivot),
   and one with all the pages that come after it (page number >= pivot). Once you've sorted the
   two piles, you'll put the sorted "less than" pile on top of the pivot and the pivot on top of
   the sorted "greater than" pile. To sort each pile, you'd repeat this process of choosing a pivot and 
   making two piles until you can't divide them any further.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
   Randomness helps to ensure the average O(n log n) time complexity of when the list is
   partitioned into two lists to be sorted, one that's less than the pivot and one that's
   greater than or equal to the pivot. The partitions must be, on average, half the length
   of the list being partitioned for this to occur. If the pivot is always the smallest or
   largest element (which would occur if choosing the first element in an already sorted list),
   you'd get the worst case O(n^2) time complexity, since the depth of recursion would be n
   rather than the average / best case depth of log n.

3. **Where does sorting show up in software you actually use?**
   Sorting is everywhere! Users can sort the entries in a spreadsheet, sort products on a shopping
   website by price, and sort files by name, date created, or type. Sorting also happens behind
   the scenes, like when search engines give results based on relevance, location, and authority.
   Video games use sorting to figure out which objects are closer or further from the "camera" to
   determine what's visible at any given time.  

