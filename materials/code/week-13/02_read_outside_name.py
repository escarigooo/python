"""A function can read a name of the main program. It works, but avoid it."""

# a name of the main program
rate = 2

# the function: rate is not made in here, so Python finds it outside
def double(x):
    return x * rate

# the answer
print(double(5))
