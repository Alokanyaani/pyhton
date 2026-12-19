class Employee:
    a=1
    @classmethod
    def show(cls):
        print(f"The class attributes of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]

b=Employee()
b.name="Alok Kumar"
b.a=45
print(b.fname,b.lname)
b.show()