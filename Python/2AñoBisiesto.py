print("Determinar año bisiesto")
year=int(input("Ingrese un año: "))
if (year % 4==0 and year % 100 != 0) or (year % 400 == 0):
    print("EL año es bisiesto")
else:
    print("El año no es bisiesto")