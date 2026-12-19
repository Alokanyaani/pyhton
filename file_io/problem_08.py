with open("file_i_o/this.txt") as f:
    content=f.read()

with open("file_i_o/this_copy.txt","w") as f:
    f.write(content)
