num = int(input("Enter a number: "))

with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{num} x {i} = {num * i}\n")

print(f"Multiplication table of {num} stored in table.txt.")