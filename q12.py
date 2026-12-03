students = ["Aarav", "Diya", "Rohan", "Sneha", "Vikram"]

with open("students.txt", "w") as file:
    for name in students:
        file.write(name + "\n")

print("Five student names written to students.txt.")