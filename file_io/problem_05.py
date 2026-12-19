words=["Donkey","bad","ganda"]

with open("file_i_o/filefor_prob_04.txt","r") as f:
    c=f.read()
for word in words:
    c=c.replace(word,"#"*len(word))

with open("file_i_o/filefor_prob_04.txt","w") as f:
    f.write(c)