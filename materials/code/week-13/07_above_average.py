"""above_average calls average to decide: is a value above the average?"""

# the tool: the average of three numbers
def average(a, b, c):
    return (a + b + c) / 3

# the function that uses it: it has its own a, b and c
def above_average(a, b, c, value):
    return value > average(a, b, c)

# the question, asked without knowing how an average is worked out
print(above_average(10, 20, 30, 25))
