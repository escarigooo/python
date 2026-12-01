"""Recap 3 · Choose the fragment

all_above(M, limit) must return True only when every value of the matrix M is above limit.
The program ends with the print under the fragments, which must show False False True.
One of A to F is right: pick it, and say what each of the others does instead.
"""

# Each candidate below is switched off with a "# " in front of its lines.
# Switch one on at a time (in PyCharm: select its lines, then Ctrl + /),
# run the file, and compare what it prints with the output asked for.
# With every candidate switched off, the file stops with a NameError.

# A
# def all_above(M, limit):
#     for row in M:
#         for value in row:
#             if value <= limit:
#                 return False
#     return True

# B
# def all_above(M, limit):
#     for row in M:
#         for value in row:
#             if value <= limit:
#                 return False
#             else:
#                 return True

# C
# def all_above(M, limit):
#     for row in M:
#         for value in row:
#             if value <= limit:
#                 return False
#         return True

# D
# def all_above(M, limit):
#     for row in M:
#         for value in row:
#             ok = value > limit
#     return ok

# E
# def all_above(M, limit):
#     for row in M:
#         if row <= limit:
#             return False
#     return True

# F
# def all_above(M, limit):
#     for row in M:
#         for value in row:
#             if value <= limit:
#                 return False

# the print under the fragments
print(all_above([[5, 9], [7, 2]], 4), all_above([[5, 1], [7, 8]], 4), all_above([[5, 9], [7, 8]], 4))
