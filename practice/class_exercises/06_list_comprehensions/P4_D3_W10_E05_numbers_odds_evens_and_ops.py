"""P4 | D3 | Source: Week 10 handout, Exercise 5

Using list comprehensions, create:
- nums: integers 1 through 10;
- ops: each nums value multiplied by 3, then reduced by 1;
- oddn: the odd values from nums;
- evenn: the even values from nums.

Print all four lists.
"""

# TODO: Create all four lists with comprehensions and print them.

nums = [i for i in range(1, 11)]
ops = [j*3-1 for j in nums]

print(ops)