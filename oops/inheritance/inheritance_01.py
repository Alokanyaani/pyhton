class Employee:
    company="ITC"
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company="ITC INFOTECH"
#     def show(self):
#         print(f"The name of is {self.name} and the salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good in {self.language}")
class Programmer(Employee):
    company="ITC INFOTECH"

    def showLanguage(self):
        print(f"The name is {self.name} and he is good in {self.language}")


a=Employee()
b=Programmer()
print(a.company,b.company)
    