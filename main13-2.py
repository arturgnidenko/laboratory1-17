from complex_module import COMPLEX

num1 = COMPLEX()
num1.SetReal(4)
num1.SetImaginary(3)

num2 = COMPLEX(2, -5)

print("Перше число:")
num1.ShowComplex()

print("Друге число:")
num2.ShowComplex()

sum_num = COMPLEX(num1.Real + num2.Real, num1.Imaginary + num2.Imaginary)
print("Сума чисел:")
sum_num.ShowComplex()

diff_num = COMPLEX(num1.Real - num2.Real, num1.Imaginary - num2.Imaginary)
print("Різниця чисел:")
diff_num.ShowComplex()
