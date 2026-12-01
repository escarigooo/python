"""Exercise 10 · Convert Fahrenheit to Celsius ★

Read to_celsius — a function you have written since week 2. Run it.
Now start a new program that needs it too — and notice what you have to do to use it there.
"""

def to_celsius(f):
    return (f - 32) * 5 / 9

print(to_celsius(98.6))
