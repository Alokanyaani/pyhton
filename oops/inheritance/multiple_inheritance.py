class Employee:
    company="ITC"
    name="Alok"
    salary=1300000
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.salary}")

class Coder:
    language="Python"
    def printlanguage(self):
        print(f"Out of all the language here is your language favourite {self.language}")
class Programmer(Employee,Coder):
    company="ITC INFOTECH"

    def showLanguage(self):
        print(f"The name is {self.name} and he is good in {self.language}")


a=Employee()
b=Programmer()

b.show()
b.showLanguage()
b.printlanguage()
    