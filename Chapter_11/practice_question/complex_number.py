class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    # method to add two complex numbers
    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    # method to display complex number
    def __str__(self):
        return f"{self.real} + {self.imag}i"


# Example usage
num1 = ComplexNumber(3, 4)   # 3 + 4i
num2 = ComplexNumber(1, 2)   # 1 + 2i

result = num1 + num2
print("Sum =", result)   # Output: Sum = 4 + 6i
