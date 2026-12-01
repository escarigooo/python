"""Recap 1 · Predict what it prints

Read the program below and write exactly what it prints — every line, in order.
If it stops with an error, say at which line and why.
On paper, before any run. Then run it and compare.
"""

def show(n):
    print("show", n)

def twice(n):
    print("twice", n)
    return n * 2

a = twice(3)
b = show(a)
print(a, b)
print(twice(show(1)))
