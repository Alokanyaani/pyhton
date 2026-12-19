class Employee:
    language="py" # This is a class attribute
    salary=1200000


alok=Employee()
alok.name="alok"  # This is an instance attribute
print(alok.name,alok.language,alok.salary)
rohan=Employee()
rohan.name="rohan"
print(rohan.name,rohan.salary,rohan.language)

# Here name is a instance attribute and salary and language is class attributes as they directly belongs to class
