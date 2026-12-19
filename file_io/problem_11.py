with open("file_i_o/old.txt") as f:
    content=f.read()

with open("file_i_o/renamed_by_python.txt","w") as f:
    f.write(content)