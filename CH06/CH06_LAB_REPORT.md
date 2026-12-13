# Lab Report — Chapter 6: Breadth-First Search

## Test Results

```
True
True
2
['you', 'claire', 'thom', 'diego']

```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - *Asking your friends, then their friends, is exactly it. Say what the queue corresponds to.*
   If you wanted to use breadth-first search to find the closest connection of yours who can play the piano,
   you'd start by asking all your friends if they can play the piano. If you don't find anyone, you'd ask all
   of your friends' friends. If you still don't find anyone, you'd ask all of their friends, and so on, until
   you find someone (or until there's nobody left to ask). The queue in BFS corresponds to the people you still 
   need to search, in the order of how closely connected you are. Whenever you ask a friend, you add their 
   friends to the end of the queue, so that once you've asked all your friends, the next people in the queue to 
   ask are their friends.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
   If you don't keep track of who you've already searched, you would end up in an infinite loop of asking the
   same people over and over. Say your friend Emma is friends with your other friend Shannon. Instead of asking
   each of them, and then moving on to the rest of the connections, every time you ask Emma, you add Shannon to
   the queue, and every time you ask Shannon, you add Emma to the queue. 

3. **Where does this show up in real software?**
   An example of this in real software is when social media sites suggest people you may know. They determine
   who you might know by finding the shortest path between you and other users on the site who you're not yet
   friends with, and then they suggest the people who are the most closely connected to you. If your friend is
   friends with someone, it's pretty likely you might know them too. But if the shortest path to someone is that
   your friend's friend's friend is friends with them, there's a good chance you don't know them.
