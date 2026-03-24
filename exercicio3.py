a = float(input("Digite o primeiro lado: "))
b = float(input("Digite o segundo lado: "))
c = float(input("Digite o terceiro lado: "))

if a < b+c and b < a + c and c < a + b:
   if a == b == c:
        print("Triangulo Equilatero")
   elif a == b or a == c or b == c:
        print("Triangulo Isosceles")
   else:
        print("Triangulo Escaleno")
else:
        print("Nao forma um triangulo")