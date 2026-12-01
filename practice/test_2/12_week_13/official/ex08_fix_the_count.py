"""Exercise 8 · Fix the count

count_above should return how many values of the matrix are above limit — for this grid, 3.
The program runs, raises nothing, and prints 1. Find every mistake and fix it.
"""

def count_above(M, limit):
    for row in M:
        count = 0
        for value in row:
            if value > limit:
                count = count + 1
        return count

grid = [[4, 9], [7, 2], [8, 1]]
print(count_above(grid, 5))
