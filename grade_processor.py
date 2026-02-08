# Grade Processor

# Student records: name, scores list
students = [
  {"name": "Alice", "scores": [85, 92, 78, 90]},
  {"name": "Bob", "scores": [72, 68, 75, 70]},
  {"name": "Charlie", "scores": [95, 98, 93, 96]},
  {"name": "Diana", "scores": [55, 60, 58, 62]},
  {"name": "Eve", "scores": [88, 84, 90, 86]}
]

# Calculate average score for each student
students_with_avg = list(map(
  lambda s: {**s, "average": sum(s["scores"]) / len(s["scores"])},
  students
))

print("Student Averages:")
for student in students_with_avg:
  print(f"  {student['name']}: {student['average']:.1f}")

print()

# Filter students with average >= 80
honors = list(filter(lambda s: s["average"] >= 80, students_with_avg))
print("Honors Students (>=80):")
for student in honors:
  print(f"  {student['name']}: {student['average']:.1f}")

print()

# Sort by average, descending
ranked = sorted(students_with_avg, key=lambda s: s["average"], reverse=True)
print("Class Rankings:")
for rank, student in enumerate(ranked, 1):
  print(f"  {rank}. {student['name']}: {student['average']:.1f}")

print()

# Find top scorer's best score
top_student = ranked[0]
best_score = max(top_student["scores"])
print(f"Top Student: {top_student['name']}")
print(f"  Average: {top_student['average']:.1f}")
print(f"  Best Score: {best_score}")
