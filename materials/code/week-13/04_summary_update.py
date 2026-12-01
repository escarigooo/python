"""Names live in a scope, objects do not: one call, a number and a list."""

# the names of the main program
n = 10
grades = [15, 12, 18]

# the function: x moves to a new object; the list itself is changed
def update(x, scores):
    x = x + 4
    scores[0] = 25

update(n, grades)

# the answer: n kept its 10, the list kept the change
print(n, grades)
