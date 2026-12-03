import os

old_name = "old_file.txt"
new_name = "renamed_file.txt"

with open(old_name, "w") as f:
    f.write("File to be renamed.")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
print(f"Renamed '{old_name}' to '{new_name}'.")