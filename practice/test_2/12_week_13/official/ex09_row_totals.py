"""Exercise 9 · The total of each row

Write row_totals: it takes a matrix and returns a list with the total of each row.
Build it by calling total, given in the panel — one return, with week 10’s comprehension.
The call and the output below fix the shape.
"""

def total(numbers):
    s = 0
    for n in numbers:
        s = s + n
    return s
# your row_totals here
print(row_totals([[1, 2], [3, 4], [5, 6]]))

# the output the program must show:
# >>> [3, 7, 11]
