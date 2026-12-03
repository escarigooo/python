"""P5 | D5 | Hard exam drill 4: Write a seat-reservation program

The theatre map is a matrix. A dot means a free seat; X means it is taken.
Write a complete program using the starter data below.

The program must:
1. Keep asking for a row and seat as two comma-separated positive integers,
   such as 2,3. The user enters STOP (in any capitalization) to finish.
2. Strip spaces around the input. Reject malformed input, non-integers, and
   positions outside the matrix without letting the program crash.
3. Use a function reserve_seat(seats, row, column). It receives zero-based
   indexes, marks a free seat as X and returns True, or returns False if it is
   already taken. The caller converts the user's one-based positions to indexes.
4. Print a clear message for each successful or rejected reservation.
5. After STOP, print the final seat map using nested loops.
6. Use a double list comprehension to make a list of all remaining free seats,
   then print how many are left.

Use while, break, conditions, split(), strip(), upper(), isdigit(), int(),
functions with return values, matrix indexing, loops, and a double list
comprehension. Do not use try/except, dictionaries, or imports.

Suggested manual checks: reserve a free seat, reserve the same seat twice,
enter a row that is too large, enter 0, enter letters, enter only one number,
and then type STOP.
"""

seats = [
    [".", ".", "X", "."],
    ["X", ".", ".", "."],
    [".", "X", ".", "."],
]


# TODO: Define reserve_seat(seats, row, column).


# TODO: Write the input, validation, and reservation loop.


# TODO: Print the final seat map with nested loops.


# TODO: Build the remaining free-seat list with a double comprehension.
