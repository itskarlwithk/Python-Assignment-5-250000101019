name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
marks = input("Enter marks: ")

with open("student_record.txt", "w") as file:
    file.write(f"Name       : {name}\n")
    file.write(f"Roll Number: {roll_no}\n")
    file.write(f"Marks      : {marks}\n")

print("Student details saved to student_record.txt.")