print("Verificar si una persona puede votar (edad >= 18 y nacionalidad = Colombiana)")
edad=int(input("Ingrese su edad: "))
nacionalidad=str(input("Ingrese su nacionalidad (Colombiana/Extranjera): "))
if (edad >= 18) & (nacionalidad==("Colombiana")):
    print ("Usted puede votar")
else:
    print("Usted no puede votar")
