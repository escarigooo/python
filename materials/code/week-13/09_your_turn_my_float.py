"""Your turn: my_float, a conversion to float that never stops the program."""

# one solution: ask before you convert; three ways out, one return each
def my_float(n):
    # already a number
    if type(n) == int or type(n) == float:
        return float(n)
    # a string that holds a number: without one dot, all digits
    if type(n) == str and n.replace(".", "", 1).isdigit():
        return float(n)
    # anything else: None, on purpose
    return None

# the given calls
print(my_float(3), my_float("2.5"))
print(my_float("abc"), my_float("1.2.3"))
