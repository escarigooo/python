"""A ring is a big circle minus a small one: ring_area calls area twice."""

# last lecture's function: the area of one circle
def area(r):
    return 3.14159 * r * r

# the new function: the formula is not written again, area is called
def ring_area(outer, inner):
    return area(outer) - area(inner)

# the answer
print(ring_area(5, 2))
