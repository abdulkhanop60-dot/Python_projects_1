class Calculator:
    def __init__(self , n):
        self.n = n
    def Square(self):
        print(f"The Square Is : {self.n*self.n}")
    def Cube(self):
        print(f"The Cube Is : {self.n*self.n*self.n}")
    def Squareroot(self):
        print(f"The Squareroot Is : {self.n**1/2}")
    @staticmethod
    def hello():
        print("Hello There!")    
a = Calculator(4)
a.hello()
a.Square() 
a.Cube()
a.Squareroot()           