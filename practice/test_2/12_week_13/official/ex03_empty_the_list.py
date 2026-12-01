"""Exercise 3 · Empty the list

reset should empty the list it is handed.
The program runs, raises nothing, and prints [15, 12, 18] [15, 12, 18].
Fix reset so that the program prints [] [] — reset must still have no return.
"""

def reset(scores):
    scores = []

grades = [15, 12, 18]
other = grades
reset(grades)
print(grades, other)
