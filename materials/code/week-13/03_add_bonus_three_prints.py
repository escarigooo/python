"""The shape of plus_4 with a list: the list outside changes."""

# the function: scores is a second name for the list handed in
def add_bonus(scores):
    scores[0] = scores[0] + 10
    print(f"scores is {scores}")
    return scores

# the main program
grades = [15, 12, 18]
b = add_bonus(grades)

# the answer: the name inside, the name outside, what came back
print(f"grades is {grades}")
print(f"b is {b}")
