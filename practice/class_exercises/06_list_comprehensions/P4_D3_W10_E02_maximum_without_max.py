"""P4 | D3 | Source: Week 10 handout, Exercise 2

Use a list comprehension to ask the user for four integers and build a list.
Print the largest value without using max().

Example: [3, 17, 9, 12] -> The maximum is 17
"""

# TODO: Build the list with a comprehension and find its maximum manually.

A = [input("4 Integres: ") for i in range(4)]

largest = A[0]
for i in A:
    if i > largest:
        largest = i

print(f"The maximum is {largest}")