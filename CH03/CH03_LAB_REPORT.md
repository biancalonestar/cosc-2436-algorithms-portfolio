# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```
----- Task 1: find_file -----
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
<- exiting: /root
/root/documents/taxes/2023.pdf
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
  -> entering: /root/music
    -> entering: /root/music/song1.mp3
    <- exiting: /root/music/song1.mp3
    -> entering: /root/music/song2.mp3
    <- exiting: /root/music/song2.mp3
    -> entering: /root/music/playlists
      -> entering: /root/music/playlists/workout.m3u
      <- exiting: /root/music/playlists/workout.m3u
    <- exiting: /root/music/playlists
  <- exiting: /root/music
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
None
----- Task 2: count_files -----
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: photo.jpg
  <- exiting: photo.jpg
  -> entering: documents
    -> entering: resume.docx
    <- exiting: resume.docx
    -> entering: cover_letter.docx
    <- exiting: cover_letter.docx
    -> entering: taxes
      -> entering: 2022.pdf
      <- exiting: 2022.pdf
      -> entering: 2023.pdf
      <- exiting: 2023.pdf
    <- exiting: taxes
  <- exiting: documents
  -> entering: music
    -> entering: song1.mp3
    <- exiting: song1.mp3
    -> entering: song2.mp3
    <- exiting: song2.mp3
    -> entering: playlists
      -> entering: workout.m3u
      <- exiting: workout.m3u
    <- exiting: playlists
  <- exiting: music
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
9
----- Task 3: total_size -----
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: photo.jpg
  <- exiting: photo.jpg
  -> entering: documents
    -> entering: resume.docx
    <- exiting: resume.docx
    -> entering: cover_letter.docx
    <- exiting: cover_letter.docx
    -> entering: taxes
      -> entering: 2022.pdf
      <- exiting: 2022.pdf
      -> entering: 2023.pdf
      <- exiting: 2023.pdf
    <- exiting: taxes
  <- exiting: documents
  -> entering: music
    -> entering: song1.mp3
    <- exiting: song1.mp3
    -> entering: song2.mp3
    <- exiting: song2.mp3
    -> entering: playlists
      -> entering: workout.m3u
      <- exiting: workout.m3u
    <- exiting: playlists
  <- exiting: music
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
374
----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
      workout.m3u
  empty_folder
  
```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   The book describes a scenario where you're looking for a key somewhere within a box of nested boxes. You can recursively search for the key by picking up every item in the box one by one, checking whether it's the key, and if it's not, checking whether it's a box. If it's a box, you open it and repeat the process with the contents of this box. There are two base cases. One base case is that the item you just picked up is the key you're looking for. When this occurs, you've found the key and can stop looking. Another base case is that the box you're currently searching does not contain the key or any other boxes. When this occurs, you can go back to the box you found this box in and finish searching its contents (and then if you still haven't found the key, you go back to the box you found that one in and finish searching its contents, and so on).

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
   When you encounter an empty folder while searching for a certain file, adding up file sizes, or counting the number of files, you know there's nothing left to do with this folder and return None, 0, or 0 (depending on whether you're searching for a file, adding up file sizes, or counting files) to the calling function to continue iterating through the items in the folder you just came from. Treating an empty folder as an error would stop this process, causing the entire program to stop rather than continuing through the process of traversing the file system.

3. **A folder nested 10,000 levels deep would crash your code. Why?**
   Since we're solving the problem with recursion, every time we need to look at the contents of a sub-folder, we're making recursive calls that get pushed onto the stack, and memory is allocated for each call. The calling function doesn't return and get popped from the stack until the function it has called returns, and that function doesn't return and get popped from the stack until any functions it has called return, and so on. If the function recurses too many times, the call stack grows until it uses all the memory allocated to it, and the program crashes.
