class Empleado:
    def __init__(self, identificacion, nombre, horas_trabajadas, sueldo_hora):
        self.identificacion = identificacion
        self.nombre = nombre
        self.horas_trabajadas = horas_trabajadas
        self.sueldo_hora = sueldo_hora

    def calcular_salario(self):
        return self.horas_trabajadas * self.sueldo_hora

def main():
    empleados = []
    cantidad_empleados = int(input("Digite la cantidad de músicos(empleados): "))

    for i in range(cantidad_empleados):
        print("-----------------------------------------------------")
        print("             NÓMINA AGRUPACIÓN VALLENATA             ")
        print("-----------------------------------------------------")
        print(f"\nMúsico {i + 1}:")
        identificacion = input("Digite la identificacion del músico: ")
        nombre = input("Tipo de músico: ")
        horas_trabajadas = float(input("Horas trabajadas por el músico: "))
        sueldo_hora = float(input("Digite el sueldo por hora del músico: "))

        empleado = Empleado(identificacion, nombre, horas_trabajadas, sueldo_hora)
        empleados.append(empleado)

    nomina_total = sum(emp.calcular_salario() for emp in empleados)

    print(f"\n El valor total de la nomina es: {nomina_total}")

if __name__ == "__main__":
    main()