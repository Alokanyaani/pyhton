def sumOfnNum(n):
    # if(n==0):
    #     return 0
    # return n+sumOfnNum(n-1)
    return int(n*(n+1)/2)

a=int(input("Enter Number: "))

s=sumOfnNum(a)
print(s)
