word="Donkey"

with open("file_i_o/filefor_prob_04.txt","r") as f:
    c=f.read()

cNew=c.replace(word,"####")
with open("file_i_o/filefor_prob_04.txt","w") as f:
    f.write(cNew)