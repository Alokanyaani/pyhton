class Demo:
    a=5

o=Demo()
print(o.a) # Print the class attributes because instance attributs is not present
o.a=2 # set instance attributs
print(o.a) # Print the instance attributes because instance attributs is present
print(Demo.a) # pritn the class attributs.
# class attributes is not change