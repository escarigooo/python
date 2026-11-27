"""Write the function count_above: it takes a list of numbers and a limit,
and hands back how many of the numbers are above the limit.
The call is given in the panel; the output below is what it must show.
Use this lecture’s parameters and return, around week 6’s counter.

The output to produce:
>>> 3
"""

def count_above(numbers, limit):
    count = 0
    for number in numbers:
        if number > limit:
            count += 1
    return count

print(count_above([12, 7, 15, 10, 18], 10))
