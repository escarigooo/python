"""P4 | D2 | Source: Week 08 handout, Exercise 3

Choose an integer from 1 to 10 in your program. Ask the user to guess it.
Keep asking with a while loop until the guess is correct, then print "Congrats!".

Example: secret number 8; guesses 3, 5, 8; output: Congrats!
"""

# TODO: Choose the number, read guesses, and repeat until correct.
integer_to_guess = 8
guess = int(input("Guess the number (between 1 and 10): "))
while guess != integer_to_guess:
    print("Didnt guess the right one")
    guess = int(input("Guess the number (between 1 and 10): "))
print("Congrats!")
