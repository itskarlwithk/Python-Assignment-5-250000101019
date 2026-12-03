import os

path = "."
print(f"Files in '{os.path.abspath(path)}':")

for entry in os.listdir(path):
    if os.path.isfile(os.path.join(path, entry)):
        print(entry)