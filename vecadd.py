# vecadd.py

def vector_add(a, b):
    return [x + y for x, y in zip(a, b)]

def dot_product(a, b):
    return sum(x * y for x, y in zip(a, b))

v1 = [1, 2, 3]
v2 = [4, 5, 6]

print("Vector Addition:", vector_add(v1, v2))
print("Dot Product:", dot_product(v1, v2))
