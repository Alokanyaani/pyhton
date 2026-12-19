age=int(input("Enter your age: "))

if(age%2==0):
    print("Age is even")
    if(age>18):
        print("now, your age is good for marriage")
    elif(age==18):
        print("wait one year then you ready for marriage")   
    else:
        print("your age is not prafact marriage")
else:
    print("Age is odd")
    if(age%2!=0 and age>18):
        print("now your age is good for marraige but your age is odd number, wait one year then you are ready for marraige")
    elif(age%2!=0 and age<18):
        print("you wait some year then you ready for marraige and try when your age is even")