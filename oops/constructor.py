class Employee:
    language="py" # This is a class attribute
    salary=1200000

    def __init__(self,name,salary,language):
        self.salary=salary
        self.language=language
        self.name=name
        print("i am creating an object")

    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good morning")

alok=Employee("Alok",1300000,"java")
# alok.language="java"  # This is an instance attribute
print(alok.name,alok.language,alok.salary)
# alok.getinfo()
# alok.greet()
