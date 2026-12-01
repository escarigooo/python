"""Recap 5 · Predict what it prints

Read the program below and write exactly what it prints — one line.
On paper, before any run. Then run it and compare.
"""

def cut(values, n):
    rest = values
    while len(rest) > n:
        rest.pop()
    values = values + [0]
    return rest

nums = [1, 2, 3, 4]
kept = cut(nums, 2)
kept.append(9)
print(nums, kept, nums == kept)
