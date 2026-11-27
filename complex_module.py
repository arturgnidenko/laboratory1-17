class COMPLEX:
    def __init__(self, real=0.0, imaginary=0.0):
        self.Real = real
        self.Imaginary = imaginary

    def __del__(self):
        print(f"Об'єкт комплексного числа ({self.Real} + {self.Imaginary}i) видалено.")

    def SetReal(self, real):
        self.Real = real

    def SetImaginary(self, imaginary):
        self.Imaginary = imaginary

    def ShowComplex(self):
        if self.Imaginary >= 0:
            print(f"{self.Real} + {self.Imaginary}i")
        else:
            print(f"{self.Real} - {abs(self.Imaginary)}i")
