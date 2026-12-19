def checkgreaterElement(a,b,c):
    if(a>b and a>c):
        return f"a = {a} is greater"
    elif b>a and b>c:
        return f"b = {b} is greater"
    else:
        return f"c = {c} is greater"

a=int(input("Enter first Num: "))
b=int(input("Enter second Num: "))
c=int(input("Enter third num: "))

print(checkgreaterElement(a,b,c))