gastos = []

print("Resumen de gasto de agua")
print("Para salir del sistema, escriba -1")

dia = 1
contador = 0 
limite = 30

while True:
    litros = float(input(f"Litros consumidos del día {dia}: "))
    
    if litros == -1:
        break
    elif litros <= 0:
        print("Ingrese un número mayor a 0")
        continue
    
    gastos.append(litros)
    dia += 1
    contador += 1
    
    if contador == limite:
        print("\n ya llego al mes")
        contador = 0


if len(gastos) > 0:
    print("\n--- REGISTRO FINAL ---")
    print("Días registrados:", len(gastos))
    print("Total de registros con contador:", contador)
    print("Promedio de gasto:", sum(gastos) / len(gastos))
    print("Mayor gasto:", max(gastos))
    print("Menor gasto:", min(gastos))
    print("Gasto en orden ascendente:", sorted(gastos))
else:
    print("No se registraron consumos.")
