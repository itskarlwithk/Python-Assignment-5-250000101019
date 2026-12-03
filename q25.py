with open("mode_wplus.txt", "w+") as file:
    file.write("Written in w+ mode.")
    file.seek(0)
    print("Read back:", file.read())