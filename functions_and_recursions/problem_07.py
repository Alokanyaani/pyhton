def list(l,word):
    n=[]
    for i in l:
        if not(i==word):
            n.append(i.strip(word))
    return n

l=["Alok", "Rohan", "Shubham", "an"]
print(list(l,"an"))