sub1=int(input("Enter subect1 marks: "))
sub2=int(input("Enter subject2 marks: "))
sub3=int(input("Enter subject3 marks: "))

total_percent=(100*(sub1+sub2+sub3))/300

if total_percent>=40 and sub1>=33 and sub2>=33 and sub3>=33 :
    print("pass")
else:
    print("Fail")