"""Exercise 6 · Fix the function

all_positive should return True only when every value of the list is above zero.
The program should print False False True; it prints True False True. Find what is wrong and fix it.
"""

def all_positive(values):
    for v in values:
        if v > 0:
            return True
        else:
            return False

print(all_positive([3, -1, 7]), all_positive([-2, 5]), all_positive([4, 6]))
