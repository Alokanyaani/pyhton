marks=int(input("Enter marks: "))

if marks >=90 and marks<=100:
    print("Excellent")
elif marks>=80 and marks<90:
    print("grad A")
elif marks>=70 and marks<80:
    print("grad B")
elif marks>=60 and marks<70:
    print("grad C")
elif marks>=50 and marks<60:
    print("grad D")
else:
    print("Fail")