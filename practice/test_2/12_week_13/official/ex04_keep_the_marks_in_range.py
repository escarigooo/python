"""Exercise 4 · Keep the marks in range

Write in_range: it returns True when value is between low and high, both included.
Then write keep_in_range: it returns a new list with the values that are in range —
it must call in_range, in one comprehension.
The list handed in must not change.
"""

# your two functions here

marks = [4, 12, 20, 9, 15]
print(keep_in_range(marks, 10, 20), marks)

# the output the program must show:
# >>> [12, 20, 15] [4, 12, 20, 9, 15]
