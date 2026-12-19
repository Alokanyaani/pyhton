class Programmer:
    company="Microsoft"
    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode

p=Programmer(input("Enter name: "),int(input("Enter salary: ")),int(input("Enter pincode: ")))
print(p.name,p.salary,p.pincode,p.company)