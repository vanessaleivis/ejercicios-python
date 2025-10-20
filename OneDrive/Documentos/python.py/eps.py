pacientes = []

def nombre():
    paciente = input("Ingrese su nombre: ").strip()

    if paciente.upper() == "FIN":
        return "FIN"

    if paciente == "":
        raise Exception("No puede enviar vacíos")

    print("""
          Seleccione el servicio que solicita:
          1. Medicina general 
          2. Exámenes de laboratorio
          3. Odontología
    """)

    try:
        servicio = int(input("Escoja el servicio que solicita: ").strip())
    except ValueError:
        print("Debe ingresar un número válido.")
        return

    match servicio:
        case 1: 
            servicio = "Medicina general"
        case 2:
            servicio = "Exámenes de laboratorio"
        case 3:
            servicio = "Odontología"
        case _:
            print("Opción no válida")
            return

    return (paciente, servicio)


while True:
    registro = nombre()
    
    if registro == "FIN":
        print("\nRegistro completo.\n")
        break

    if registro is None:
        continue  

    pacientes.append(registro)

print("\n agenda")
print("Total turnos:", len(pacientes))

if len(pacientes) > 0:
    print("Primer paciente:", pacientes[0][0])
    print("Último paciente:", pacientes[-1][0])

    nombres = [p[0] for p in pacientes]
    nombres.sort()
    print("Listado alfabético de pacientes:", nombres)

    servicios = {
        "Medicina general": 0,
        "Exámenes de laboratorio": 0,
        "Odontología": 0
    }

    for p in pacientes:
        if p[1] in servicios:
            servicios[p[1]] += 1

    print("\nCantidad de turnos por servicio:")
    for servicio, cantidad in servicios.items():
        print(f"{servicio}: {cantidad}")
else:
    print("No se registraron pacientes.")
