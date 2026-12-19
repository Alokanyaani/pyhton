def printstar(n):
    for i in reversed(range(0,n)):
        print("*"*(i+1))



n=int(input("Enter num: "))
print(printstar(n))