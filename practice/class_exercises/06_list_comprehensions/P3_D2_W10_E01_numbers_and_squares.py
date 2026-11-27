"""P3 | D2 | Source: Week 10 handout, Exercise 1

Use a list comprehension to create a list of integers from 1 through 20.
Use another list comprehension to create a list of their squares.

Expected squares:
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256,
 289, 324, 361, 400]
"""

# TODO: Create and print both lists using comprehensions.
A = [i for i in range(1, 21)]
print(A)
B = [j*j for j in A]
print(B)