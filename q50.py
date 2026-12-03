import os

filename = "lifecycle_demo.txt"

# 1. Create and write data
file = open(filename, "w")
file.write("Complete file lifecycle demonstration.\n")
file.close()

# 2. Read contents and close
file = open(filename, "r")
print("File contents:", file.read().strip())
file.close()

# 3. Delete the file
if os.path.exists(filename):
    os.remove(filename)
    print(f"'{filename}' has been deleted.")