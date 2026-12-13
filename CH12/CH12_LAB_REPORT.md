# Lab Report — Chapter 12: K-Nearest Neighbors

## Test Results

```
[{'features': [6, 4], 'label': 'orange', 'distance': 1.4142135623730951}, {'features': [7, 3], 'label': 'orange', 'distance': 2.0}, {'features': [6, 3], 'label': 'orange', 'distance': 2.23606797749979}]
orange
dog
cat
dog
standard
premium
likes
4.666666666666667
4.666666666666667

```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   K-nearest neighbors is a way of predicting what category an individual belongs to or what a certain value will be
   based what that individual is closest to. The distance between individuals is calculated by comparing each 
   individual's features. If we wanted to make a program that guesses whether something is an orange or a grapefruit,
   the program could find the distance between that fruit and known oranges and grapefruits by comparing the fruit's
   hue and size to the hue and size of known oranges and grapefruits. If its closest neighbors are oranges, the
   fruit is probably an orange, and vice versa. The k refers to the number of neighbors you use to make your prediction.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
   When using KNN to classify something or make a prediction, the result can change depending on k, the number of 
   neighbors you're looking at. Neither student is necessarily doing anything wrong, as there's not a "correct"
   k that will give the best results in all cases. It depends on the dataset whether you'll get more accurate results
   for a k of 1 or for a k of 15.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
   The distance between viewers can be measured by comparing their viewing histories. Viewers with more overlap in
   their viewing history are likely to have more similar taste, so recommendations can be made by suggesting things
   that a viewer's closest neighbors have watched / rated highly. In this way, the viewer's viewing history becomes
   the "features", because each thing they have watched is compared with each thing another viewer has watched to
   find the distance.
