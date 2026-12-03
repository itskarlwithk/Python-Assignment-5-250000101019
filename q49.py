import os

old_file = "initial_doc.txt"
new_file = "final_doc.txt"

with open(old_file, "w") as f:
    f.write("This text is displayed after renaming the file.")

if os.path.exists(new_file):
    os.remove(new_file)

os.rename(old_file, new_file)

with open(new_file, "r") as f:
    print("Contents of", new_file, ":", f.read())