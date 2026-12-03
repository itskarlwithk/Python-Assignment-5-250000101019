with open("demo_modes.txt", "w") as file:
    file.write("First write operation.\n")

with open("demo_modes.txt", "w") as file:
    file.write("Second write operation (overwrote previous content).\n")

with open("demo_modes.txt", "a") as file:
    file.write("Append operation (added without deleting existing content).\n")

with open("demo_modes.txt", "r") as file:
    print(file.read())