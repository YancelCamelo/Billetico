def main():

    empleados = []
    print("-----------------------------------------")
    print("         NOMINA DE LA AGRUPACION         ")
    print("-----------------------------------------")

    numero_empleados = int(input("Digite el número de integrantes de la agrupacion: "))

    for i in range(numero_empleados):
        print(f"Integrante {i + 1}:")

        identificacion = input("Cedula del integrante: ")
        nombre = input("Nombre del integrante: ")
        horas = float(input("Horas trabajadas al mes: "))
        salario = float(input("Su salario por hora: "))

        empleado = {
            "identificacion": identificacion,
            "nombre": nombre,
            "horas_trabajadas": horas,
            "salario_por_hora": salario
        }

        empleados.append(empleado)

    nomina_total = 0

    for emp in empleados:
        nomina_total += emp["horas_trabajadas"] * emp["salario_por_hora"]

    print("Nómina total de la agrupacion vallenata:", nomina_total)


if __name__ == "__main__":
    main()