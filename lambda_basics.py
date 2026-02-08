# Lambda Functions Basics

# Lambda syntax: lambda arguments: expression
square = lambda x: x ** 2
print(f"5 squared: {square(5)}")
print(f"8 squared: {square(8)}")

print()

# Lambda with multiple arguments
multiply = lambda x, y: x * y
print(f"3 * 4 = {multiply(3, 4)}")
print(f"7 * 6 = {multiply(7, 6)}")

print()

# Lambda vs regular function
def add_regular(a, b):
  return a + b

add_lambda = lambda a, b: a + b

print(f"Regular: {add_regular(10, 20)}")
print(f"Lambda:  {add_lambda(10, 20)}")

print()

# Lambda in a list
operations = [
  lambda x: x + 10,
  lambda x: x * 2,
  lambda x: x ** 2
]

num = 5
print(f"Starting with {num}:")
print(f"  Add 10:  {operations[0](num)}")
print(f"  Times 2: {operations[1](num)}")
print(f"  Squared: {operations[2](num)}")
