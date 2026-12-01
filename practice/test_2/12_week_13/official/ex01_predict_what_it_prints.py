"""Exercise 1 · Predict what it prints

Read the program below and write exactly what it prints — one line. On paper, before any run.
Then run it and compare.
"""

def add_item(basket, item):
    basket.append(item)

cart = ["tea"]
done = add_item(cart, "milk")
print(cart, done)
