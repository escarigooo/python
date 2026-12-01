"""Recap 4 · Predict what it prints

Read the program below and write exactly what it prints — one line.
On paper, before any run. Then run it and compare.
"""

def find(M, x):
    for i in range(len(M)):
        for j in range(len(M[i])):
            if M[i][j] == x:
                return [i, j]
    return []

grid = [[4, 7], [7, 1], [9, 4]]
p = find(grid, 7)
q = find(grid, 5)
grid[p[1]][p[0]] = 5
print(p, q, find(grid, 5), len(find(grid, 8)))
