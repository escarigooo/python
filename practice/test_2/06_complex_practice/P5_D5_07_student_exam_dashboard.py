"""P5 | D5 | Custom integrated review: Student Exam Dashboard

Write a complete program that collects exam scores for a class and prints a
summary report. This is a custom practice exercise, not a professor handout.

COLLECT THE DATA
1. Repeatedly ask for a student's name. The user enters STOP in any
   capitalization when there are no more students. Ignore spaces at the start
   and end of each name. If the user enters a blank name, ask again without
   asking for scores.
2. Do not allow STOP until at least two students have been entered. If STOP is
   entered too early, explain that at least two students are required and keep
   asking for a name.
3. For each name, ask for exactly three exam scores on one line, separated by
   commas. Each score must be an integer from 0 through 20, inclusive. Keep
   asking until the whole line is valid. Spaces around scores are allowed.
4. Store names in a list called names and each student's three scores as a row
   in a matrix called grades. Keep each name aligned with its row.

WRITE THESE FUNCTIONS
5. valid_scores(text) returns True only when text contains exactly three
   comma-separated integer scores, each from 0 through 20. Otherwise it returns
   False. Do not let invalid input crash the program.
6. average(row) uses a loop to calculate and return the average of one row.
7. passing_names(names, grades) returns a list of the names whose average is at
   least 10. Build this result with a list comprehension.
8. highest_score(names, grades) searches the whole matrix with nested loops and
   returns a three-item list: [highest score, student's name, exam number].
   Exam numbers start at 1. If there is a tie, keep the first one encountered.

PRINT THE REPORT
9. Print each student's name, three scores, average rounded to two decimal
   places with round(), and PASS if their average is at least 10 or FAIL
   otherwise. The printed value does not need trailing zeroes.
10. Print the class average (the average of the students' averages), the list of
    passing students, and the highest score with its student's name and exam
    number.

RESTRICTIONS
- Use while loops for input and validation, and for loops to process lists.
- Use conditions, counters or accumulators, split(), strip(), upper(),
  isdigit(), int(), append(), and f-strings where useful.
- Use break to end the input loops when the data is valid or the user enters
  STOP. Use continue when a blank name or an early STOP must be rejected.
- Do not use sum(), max(), min(), or sorted(). Calculate and search manually.
- Put the function definitions before the main program. Functions must return
  their results; do not print from inside them.

Example input (user entries are shown after each prompt):
Name or STOP: Ana de Armas
Three scores, separated by commas: 15, 17, 18
Name or STOP: Bob Smith
Three scores, separated by commas: 8, 10, 9
Name or STOP: STOP

Expected report:
--- Class report ---
Ana de Armas: [15, 17, 18] | average 16.67 | PASS
Bob Smith: [8, 10, 9] | average 9.0 | FAIL
Class average: 12.83
Passing students: ['Ana de Armas']
Highest score: 18 (Ana de Armas, exam 3)

Suggested checks: try a blank name, STOP before two students, malformed score
text, fewer or more than three scores, a score below 0 or above 20, and a tie
for the highest score.
"""

# TODO: Write the complete program. Start with valid_scores(text).
