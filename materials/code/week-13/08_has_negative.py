"""return inside a loop: say yes as soon as you know, no after the whole walk."""

def has_negative(values):
    for v in values:
        if v < 0:
            # one negative value is enough: the function ends here
            return True
    # after the loop: every value was seen, and none was negative
    return False

# the answer
print(has_negative([3, -1, 7]), has_negative([3, 1, 7]))
