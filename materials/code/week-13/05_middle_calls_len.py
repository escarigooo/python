"""A function of yours, middle, calls a function of Python's, len."""

# the function: its body calls len and uses the value that comes back
def middle(word):
    return word[len(word) // 2]

# the main program: the returned value is kept in a name, then printed
letter = middle("Lisbon")
print(letter)
