pedidos = []

def registrar_pedido():
    try:
        numero_pedido = int(input("Ingrese su número de pedido: "))
    except ValueError:
        print("Número inválido. Debe ingresar un número entero.")
        return

    if any(p["numero"] == numero_pedido for p in pedidos):
        print("Ese número ya está registrado.")
        return

    nombre = input("Ingrese nombre del cliente: ").strip()
    if nombre == "":
        print("No se puede enviar un nombre vacío.")
        return

    while True:
        print("""
Elementos disponibles:
1. Papitas a $3500
2. Helados a $1500
3. Agua a $2300
4. Empanadas a $3400
5. Salir
""")

        try:
            opcion_producto = int(input("Seleccione el número del producto que desea: "))
        except ValueError:
            print("Opción no válida. Ingrese un número.")
            continue

        if opcion_producto == 5:
            print("Saliendo del menú de productos...")
            break

        match opcion_producto:
            case 1:
                producto = "Papitas"
                precio = 3500
            case 2:
                producto = "Helado"
                precio = 1500
            case 3:
                producto = "Agua"
                precio = 2300
            case 4:
                producto = "Empanadas"
                precio = 3400
            case _:
                print("Opción no válida")
                continue

        try:
            cantidad = int(input("Ingrese la cantidad a llevar: "))
        except ValueError:
            print("Cantidad inválida. Debe ser un número entero.")
            continue

        if cantidad <= 0:
            print("La cantidad debe ser mayor a cero.")
            continue

        subtotal = precio * cantidad

        pedido = {
            "numero": numero_pedido,
            "comprador": nombre,
            "producto": producto,
            "cantidad": cantidad,
            "total": subtotal
        }

        pedidos.append(pedido)
        print(f"\nPedido registrado correctamente. Total a pagar: ${subtotal}\n")

       

while True:
    print("""
 MENÚ PRINCIPAL 
2. Mostrar pedidos
3. Salir

""")

    try:
        opcion = int(input("Seleccione una opción: "))
    except ValueError:
        print("Opción no válida. Ingrese un número.")
        continue

    if opcion == 1:
        registrar_pedido()

    elif opcion == 2:
        if not pedidos:
            print("\nNo hay pedidos registrados.\n")
        else:
            print("\n LISTA DE PEDIDOS ")
            for p in pedidos:
                print(f"Pedido #{p['numero']} - {p['comprador']} - {p['producto']} x{p['cantidad']} = ${p['total']}")
            

    elif opcion == 3:
        print("fin programa")
        break

    else:
        print("Opción no válida. Intente de nuevo.")
