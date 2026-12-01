"""Exercise 7 · Predict what it prints

Read the program below and write exactly what it prints — one line.
On paper, before any run. Then run it and compare.
"""

def drain(values, limit):
    moved = []
    while len(values) > 0 and values[0] < limit:
        moved.append(values.pop(0))
    return moved

nums = [2, 5, 9, 1]
out = drain(nums, 6)
print(nums, out)
