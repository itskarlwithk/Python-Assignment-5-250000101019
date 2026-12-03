with open("natural_numbers.txt", "w") as file:
    for i in range(1, 101):
        file.write(str(i) + "\n")

print("First 100 natural numbers stored in natural_numbers.txt.")