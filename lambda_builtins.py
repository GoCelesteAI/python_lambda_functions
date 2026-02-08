# Lambda with Built-in Functions

# map() applies a function to each item
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Numbers:  {numbers}")
print(f"Squared:  {squared}")

print()

# filter() keeps items where function returns True
scores = [45, 78, 92, 33, 88, 61, 95]
passing = list(filter(lambda x: x >= 60, scores))
print(f"Scores:  {scores}")
print(f"Passing: {passing}")

print()

# sorted() with key parameter
students = ["alice", "Bob", "charlie", "Diana"]
sorted_case = sorted(students, key=lambda s: s.lower())
print(f"Original: {students}")
print(f"Sorted:   {sorted_case}")

print()

# sorted() with tuples
people = [("Alice", 25), ("Bob", 30), ("Charlie", 20)]
by_age = sorted(people, key=lambda p: p[1])
print("Sorted by age:")
for name, age in by_age:
  print(f"  {name}: {age}")

print()

# Multiple transformations
prices = [19.99, 5.50, 12.00, 3.25]
increased = list(map(lambda x: x * 1.10, prices))
above_six = list(filter(lambda x: x > 6, increased))
print(f"Original:  {prices}")
print(f"Plus 10%:  {[round(p, 2) for p in increased]}")
print(f"Above $6:  {[round(p, 2) for p in above_six]}")
