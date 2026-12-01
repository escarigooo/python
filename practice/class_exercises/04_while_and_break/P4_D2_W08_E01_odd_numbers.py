"""P4 | D2 | Source: Week 08 handout, Exercise 1

Using a while loop, print all odd numbers smaller than 10, one per line.

Expected output:
1
3
5
7
9
"""
i = 1
while i < 10:
    if i % 2 != 0:
        print(i)
    i += 1
