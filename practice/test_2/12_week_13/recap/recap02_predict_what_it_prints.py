"""Recap 2 · Predict what it prints

Read the program below and write exactly what it prints — one line.
On paper, before any run. Then run it and compare.
"""

def clear_row(M, i):
    row = M[i]
    for j in range(len(row)):
        row[j] = 0

def clear_copy(M, i):
    row = M[i][:]
    for j in range(len(row)):
        row[j] = 0
    return row

grid = [[1, 2], [3, 4]]
a = clear_row(grid, 0)
b = clear_copy(grid, 1)
print(grid, a, b)
