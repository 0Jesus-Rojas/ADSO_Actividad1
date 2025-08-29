print("Determinar si un triángulo es equilátero, isósceles o escaleno")
Lado1=int(input("Ingrese el primer lado: "))
Lado2=int(input("Ingrese el segundo lado: "))
Lado3=int(input("Ingrese el tercer lado: "))
if Lado1==Lado2==Lado3:
    print("Es un triangulo equilatero")
elif Lado1==Lado2 or Lado2==Lado3 or Lado1==Lado3:
    print("Es un triangulo isoseles")
else:
    print("Es un triangulo escaleno")