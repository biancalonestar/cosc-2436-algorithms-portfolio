# Lab Report — Chapter 1: Binary Search


## Test Results

The growth chart shows that for smaller list sizes, the steps for linear and binary search grow at 
similar rates, but as the list sizes become larger, the steps for binary search grows slowly, while 
the steps for linear search grows rapidly.
```
9
10
9
2
128
7
8
256
8
9
1024
10
11
2048
11
12
10
10
3
100
100
6
1000
1000
9
10000
10000
13
100000
100000
16
1000000
1000000
19
10
11
```

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   If you're looking up a name in a phone book using binary search, you'd start at the very middle 
   of the phone book and check the name at the halfway point. At every step, if the name you check 
   is the name you're looking for, you've found it and can end your search. If the name you're looking 
   for occurs earlier in alphabetical order than the name you just checked, it must be in the first 
   half of the phone book, and if it occurs later in alphabetical order, it must be in the second half. 
   So from there, you check the name at the midpoint of the section you know the name would be in to 
   see whether the name should be before or after it, and then check the name at the midpoint of the 
   relevant half of that section, and so on, until you find the name.

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   Each step of binary search checks the middle item in the list and then narrows down the items that 
   will be searched in the next step by half. If you know the middle item of a sorted list is greater 
   than the item you're looking for, you know your item can only be in the first half of the list, and 
   vice versa. That one additional step for a list of double size is needed to halve the number of items 
   you still need to search.

3. **Where does binary search show up in real software?**
    Binary search shows up whenever you need to quickly find an item in a large, ordered list, for example, 
    finding a name associated to a user ID which is stored in a sorted list.