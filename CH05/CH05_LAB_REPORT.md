# Lab Report — Chapter 5: Hash Tables

## Test Results

```
MISS:
Contents of http://site.test/home
MISS:
Contents of http://site.test/about
HIT:
Contents of http://site.test/home
MISS:
Contents of http://site.test/contact
HIT:
Contents of http://site.test/home

6
3
8
4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   The method used at a coat check to quickly retrieve each person's coat works like a hash function. Each of the hangers are numbered, like the indexed slots of an array. When a person checks their coat, they're given a ticket with a number on it, and the coat is kept on the hanger with that number. When the person comes back for their coat, instead of having to search through all the coats to find the right one, the attendant goes straight to the hanger with that person's number on it. The hash function is needed to assign each key (each person) a specific index in the array (a numbered hanger) where the value (the coat) can be stored. When the value needs to be retrieved, the hash function sees the key and gives the same index again, so you can go straight to the right spot to retrieve the value. This is like the attendant assigning each person a number for which hanger their coat will go on.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
   Lookups are fast when the hash function evenly distributes values in the array. This is not the case if you use a bad hash function that results in lots of collisions, where multiple values are mapped to the same index in the array and must be stored in a linked list at that position in the array. The worst case would be that all values are mapped to the same index, so instead of searches being O(1) like an array, you essentially just have one long linked list of all your values, so searches are O(n). 

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
   Caching is used in websites to reduce the amount of times the server has to look up the same information. If a user is navigating back and forth between pages of the website, when they return to a page they were just at, caching the data for that page means the server doesn't have to go and look up the same information again to be able to show the user the same content on that page. It's saved and ready to go without needing to retrieve it again, since the work of looking it up has been done already.
