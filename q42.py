with open("info_sample.txt", "w") as f:
    f.write("Sample content for file metadata.")

file = open("info_sample.txt", "r")
print("File Name    :", file.name)
print("File Mode    :", file.mode)
print("Encoding     :", file.encoding)
print("Is Closed?   :", file.closed)
file.close()
print("After close():", file.closed)