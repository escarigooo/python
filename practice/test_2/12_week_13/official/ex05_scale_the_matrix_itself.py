"""Exercise 5 · Scale the matrix itself

Write scale_in_place: it multiplies every element of the matrix A by k, in A itself — no new matrix.
Its third parameter, return_list, decides the way out: with False the function returns nothing, as append does;
with True it also returns A, the changed matrix.
"""

# your def here

A = [[1, 2], [3, 4]]
r1 = scale_in_place(A, 10, return_list=False)
r2 = scale_in_place(A, 2, return_list=True)
print(A)
print(r1, r2)

# the output the program must show:
# >>> [[20, 40], [60, 80]]
# >>> None [[20, 40], [60, 80]]
