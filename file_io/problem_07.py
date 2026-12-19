with open("file_i_o/log.txt") as f:
    content=f.readlines()


lineNo=1
for line in content:
    if("python" in line):
        print(f"yes Python is present: in line No. {lineNo}")
        break
    lineNo+=1

else:
        print("No python is not present")