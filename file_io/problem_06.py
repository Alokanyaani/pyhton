with open("file_i_o/log.txt") as f:
    content=f.read()

if("python" in content):
    print("yes Python is present")
else:
    print("No python is not present")