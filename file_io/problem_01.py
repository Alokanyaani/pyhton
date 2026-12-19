f=open("file_i_o/poem.txt")
data=f.read()
if("twinkle" in data):
    print("The word twinkle is present in the poem")
else:
    print("The word twinkle is not present in the poem")

f.close()