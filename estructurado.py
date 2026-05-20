identificaciones = []
nombres = []
horas_trabajadas = []
sueldo_hora = []
nomina_total = 0

cantidad_empleados = int(input("Digite la cantidad de músicos de la agrupación: "))

for i in range(cantidad_empleados):
    
    print("-----------------------------------------------------")
    print("             NÓMINA AGRUPACIÓN VALLENATA             ")
    print("-----------------------------------------------------")

    identificacion = input("Digite la identificacion del músico: ")

    nombre = input("Tipo de músico: ")

    horas = float(input("Horas trabajadas por el músico: "))

    sueldo = float(input("Digite el sueldo por hora del músico: "))

    identificaciones.append(identificacion)
    nombres.append(nombre)
    horas_trabajadas.append(horas)
    sueldo_hora.append(sueldo)

for i in range(cantidad_empleados):
    nomina_total = nomina_total + horas_trabajadas[i]*sueldo_hora[i]

print("El valor total de la nomina es: ", nomina_total)