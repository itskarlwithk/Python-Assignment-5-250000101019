import os

filename = "temp_delete.txt"
with open(filename, "w") as f:
    f.write("Temporary file.")

if os.path.exists(filename):
    os.remove(filename)
    print(f"'{filename}' deleted successfully.")
else:
    print(f"'{filename}' not found.")