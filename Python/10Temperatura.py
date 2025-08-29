print("Verificar si la temperatura ingresada es adecuada para congelación (<= 0°C)")
temperatura=int(input("Ingrese la temperatura"))
if temperatura <=0:
    print("La temperatura es adecuada para la congelacion")
else:
    print("La temperatura no es adecuada para la congelacion")