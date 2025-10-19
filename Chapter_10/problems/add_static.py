class Calculator:
    def __init__(self,n):
        self.n = n

    def seuare(self):
        print(f"The square is : {self.n*self.n}")
        
    def cube(self):
        print(f"The Cube is : {self.n*self.n*self.n}")

    def seuareroot(self):
        print(f"The square root is : {self.n**(0.5)}")
        

    @staticmethod
    def hello():
        print("hello World!")

k = Calculator(25)

k.seuare()
k.seuareroot()
k.cube()
k.hello()