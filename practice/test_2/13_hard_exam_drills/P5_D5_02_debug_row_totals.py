"""P5 | D5 | Hard exam drill 2: Debug a matrix function

The function should return one total for each row and print nothing by itself.
For the matrix below, the only output should be:

[8, 7]

There are three bugs. For each one:
1. Write a short explanation in the TODO comments.
2. Rewrite the faulty line(s) below.
3. Run the program and check that it works for both a wide and a tall matrix.

Hint: Check the accumulator's scope, the number of columns in each row, and
whether the function should print or return its result.
"""

matrix = [[2, 5, 1], [4, 0, 3]]


def row_totals(matrix):
    totals = []
    total = 0

    for i in range(len(matrix)):
        for j in range(len(matrix)):
            total = total + matrix[i][j]
        totals.append(total)
        print(total)

    return totals


# TODO: Explain and fix all three bugs in row_totals().
print(row_totals(matrix))
