class Calculator:
    def __init__(self , n):
        self.n = n
    def Square(self):
        print(f"Square of number is {self.n * self.n}")
    def Cube(self):
        print(f"Cube of number {self.n * self.n * self.n}")
    def Squareroot(self):
        print(f"Square Root of number is {self.n**1/2}")
    @staticmethod
    def Greet():
        print("Hello Boyzzz")    
number = Calculator(9)
number.Square()
number.Cube()
number.Squareroot()
number.Greet()


