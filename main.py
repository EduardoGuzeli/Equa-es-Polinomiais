from sympy import symbols, Eq, solve

x = symbols("x")

# 6x = 2x + 16
equacao = Eq(6*x, 2*x + 16)
resultado = solve(equacao, x)
print(resultado)

# a) 2x - 5 = x + 1
equacao2 = Eq(2*x - 5, x + 1)
resultado2 = solve(equacao2, x)
print(resultado2)

# b) 2x + 3 = x + 4
equacao3 = Eq(2*x + 3, x + 4)
resultado3 = solve(equacao3,x)
print(resultado3)

# c) 5x + 7 = 4x + 10
equacao4 = Eq(5*x + 7, 4*x + 10)
resultado4 = solve(equacao4,x)
print(resultado4)

# d) x² - 6x + 7 = 0
equacao5 = Eq(x**2 - 6*x + 7,0)
resultado5 = solve(equacao5, x)
print(resultado5)

# b) x² + 3x - 28 = 0
equacao6 = Eq(x**2 + 3*x - 28, 0)
resultado6 = solve(equacao6,x)
print(resultado6)

# c) 4x² - 12x + 7 = 0
equacao7 = Eq(4*x**2 - 12*x + 7, 0)
resultado7 = solve(equacao7,x)
print(resultado7)

# d) x² + 8x + 16 = 0
equacao8 = Eq(x**2 + 8*x + 16,0)
resultado8 = solve(equacao8,x)
print(resultado8)

# a) x³ - 7x + 6 = 0
equacao9 = Eq(x**3 - 7*x + 6, 0)
resultado9 = solve(equacao9,x)
print(resultado9)

# b) x³ - 28x - 48 = 0
equacao10 = Eq(x**3 - 28*x - 48, 0)
resultado10 = solve(equacao10,x)
print(resultado10)

# c) 2x³ - 15x² + 27x - 10 = 0
equacao11 = Eq(2*x**3 - 15**2 + 27*x - 10,0)
resultado11 = solve(equacao11,x)
print(resultado11)

# d) x³ + 2x² - 2x - 4 = 0
equacao12 = Eq(x**3 + 2*x**2 - 2*x - 4, 0)
resultado12 = solve(equacao12,x)
print(resultado12)

# a) x⁴ - x³ - 31x² + 25x + 150 = 0
equacao13 = Eq(x**4 - x**3 - 31*x**2 + 25*x + 150,0)
resultado13 = solve(equacao13,x)
print(resultado13)

# b) x⁴ - 5x² + 4 = 0
equacao14 = Eq(x**4 - 5*x**2 + 4,0)
resultado14 = solve(equacao14,x)
print(resultado14)

# c) x⁴ - 10x² + 9 = 0
equacao15 = Eq(x**4 - 10*x**2 + 9, 0)
resultado15 = solve(equacao15, x)
print(resultado15)

# d) 2x⁴ - 4x³ + 6x² - 8x + 10 = 0
equacao16 = Eq(2*x**4 - 4*x**3 + 6*x**2 - 8*x + 10, 0)
resultado16 = solve(equacao16,x)
print(resultado16)
