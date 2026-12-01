"""Exercise 2 · Predict what it prints

Read the program below and write exactly what it prints — one line. On paper, before any run.
Then run it and compare.
"""

total = 10

def add(total, n):
    total = total + n
    return total

value = add(n=5, total=total)
add(value, 5)
print(total, value)
