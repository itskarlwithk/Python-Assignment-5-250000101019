file = open("close_demo.txt", "w")
file.write("Testing file close state.")
print("Is file closed before close()?:", file.closed)

file.close()
print("Is file closed after close()?:", file.closed)