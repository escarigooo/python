"""Recap 6 · Choose the fragment

is_square(M) must return True only when every row of M has as many elements as M has rows.
The program ends with the print under the fragments, which must show True False False.
One of A to F is right: pick it, and say what each of the others does instead.
"""

# Each candidate below is switched off with a "# " in front of its lines.
# Switch one on at a time (in PyCharm: select its lines, then Ctrl + /),
# run the file, and compare what it prints with the output asked for.
# With every candidate switched off, the file stops with a NameError.

# A
# def is_square(M):
#     for row in M:
#         if len(row) != len(M):
#             return False
#     return True

# B
# def is_square(M):
#     return len(M) == len(M[0])

# C
# def is_square(M):
#     count = 0
#     for row in M:
#         if len(row) == len(M):
#             count = count + 1
#     return count

# D
# def is_square(M):
#     for row in M:
#         if len(row) != len(M[0]):
#             return False
#     return True

# E
# def is_square(M):
#     for i in range(len(M)):
#         if len(M[i]) != i:
#             return False
#     return True

# F
# def is_square(M):
#     return [len(row) == len(M)
#             for row in M]

# the print under the fragments
print(is_square([[1, 2], [3, 4]]), is_square([[1, 2], [3]]), is_square([[1, 2, 3], [4, 5, 6]]))
