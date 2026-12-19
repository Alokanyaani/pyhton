class calculator:
    def __init__(self,n):
        self.n=n

    def square(self):
        print(f"the square is {self.n*self.n}")

    def cube(self):
        print(f"the square is {self.n*self.n*self.n}")

    def squareroot(self):
        print(f"the square is {self.n**1/2}")

    @staticmethod
    def greet():
        print("hello")
            
    
            
s=calculator(int(input()))
s.square()
s.cube()
s.squareroot()
s.greet()
