def write_file():
    with open("test.txt", "w") as f:
        f.write("Learning open source\n")

def read_file():
    with open("test.txt", "r") as f:
        print(f.read())

write_file()
read_file()
