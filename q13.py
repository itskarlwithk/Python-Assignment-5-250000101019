lines = [
    "Subject: Programming for Problem Solving\n",
    "Language: Python\n",
    "Topic: File Handling\n"
]

with open("multiline.txt", "w") as file:
    file.writelines(lines)

print("Multiple lines written using writelines().")