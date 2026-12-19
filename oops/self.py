class Employee:
    language="py" # This is a class attribute
    salary=1200000
    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good morning")

alok=Employee()
# alok.language="java"  # This is an instance attribute
alok.getinfo()
alok.greet()
