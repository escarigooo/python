"""P5 | D5 | Hard exam drill 3: Fill in a matrix search function

Fill each blank A-E so first_position() returns the [row, column] of the first
matching value. Search from left to right, then top to bottom. If the value is
not present, return [-1, -1].

Expected results:
    [0, 2]
    [2, 1]
    [-1, -1]

Do not use the in operator to search the whole matrix. Use the nested loops and
return immediately when you find the first match.
"""


def first_position(matrix, target):
    for row_index in range(____):  # A
        for column_index in range(____):  # B
            if ____:  # C
                return [____, ____]  # D, E
    return [-1, -1]


grid = [
    [4, 3, 2, 6],
    [9, 1, 5, 3],
    [6, 7, 8, 0],
]

print(first_position(grid, 2))
print(first_position(grid, 7))
print(first_position(grid, 12))
