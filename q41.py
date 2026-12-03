filename = input("Enter filename to check: ")

try:
    file = open(filename, "r")
    file.close()
    print(f"The file '{filename}' exists.")
except FileNotFoundError:
    print(f"The file '{filename}' does not exist.")