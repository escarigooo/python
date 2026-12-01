"""A name made inside a function lives inside it.

This program stops on its last line with a NameError, on purpose.
"""

# the function: x is created inside it
def set_x():
    x = 4
    print(x)

# the call: x exists while it runs, and is erased when it ends
set_x()

# the main program has no x: NameError
print(x)
