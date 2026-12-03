"""P5 | D5 | Hard exam drill 1: Trace function scope and a matrix

Do not run this file first. Write your predictions in the TODO comments:
1. What does scores contain after the first call to revise()?
2. What does first_result contain?
3. What does scores contain after the second call?
4. What does second_result contain?
5. Explain which statements mutate the caller's matrix and which only rebind
   the local parameter name.

Then run the file and compare the output with your predictions. This tests the
Week 13 distinction between changing a passed list and reassigning a parameter.
"""

scores = [[2, 4], [6, 8]]


def revise(rows):
    rows[0][1] = rows[0][1] + 1
    rows = [[value + 10 for value in row] for row in rows]
    rows[1] = [99]
    return rows


# TODO: Predict scores, first_result, and second_result before running.
first_result = revise(scores)
second_result = revise(scores)

print("Original matrix:", scores)
print("First returned matrix:", first_result)
print("Second returned matrix:", second_result)
