marks = [85, 32, 67, 90, 45]

# Total marks
total = sum(marks)

# Average marks
average = total / len(marks)

# Highest and lowest marks
highest = max(marks)
lowest = min(marks)

# Count passed students
passed = 0

for mark in marks:
    if mark >= 40:
        passed += 1

# Display result
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Passed Students:", passed)
