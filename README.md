# Billetico
Proyecto de Diseño de software

# Enunciado del ejercicio: 
Se te ha encargado el desarrollo de una aplicación de software para una compañía que necesita calcular la Nómina mensual de sus empleados. L a compañía paga a sus empleados según el número de horas trabajadas y el salario por hora acordado con cada uno. La aplicación debe registrar la identificación y el nombre de cada empleado, las horas trabajadas durante el mes y el salario por hora acordado.

**Nómina mensual de un conjunto musical**

**Aclaraciones:**

•	Tanto el número de horas trabajadas como el salario por hora pueden variar entre empleados.

Todos en el conjunto trabajan la misma cantidad de horas, sin excepción.

•	El cálculo corresponde únicamente al valor bruto mensual (sin deducciones ni impuestos).

Se calcula el salario por hora de cada trabajador, y luego se suman todas las cantidades a pagar.

•	La aplicación solo debe calcular el valor de la nómina de un único mes.

El cálculo anterior es el valor de la nómina de un solo mes.

•	Para simplificar el ejercicio, no se requiere persistencia de los datos (es decir, los datos no necesitan almacenarse de manera permanente).












## Historia de usuario ##

**Título:** Nómina mensual de un conjunto musical

**Como:** Contador del conjunto.

**Quiero:** Ingresar -> Identificación, nombre, horas trabajadas y salario por hora.
 
**Para:** Calcular automáticamente la nómina mensual individual de cada empleado y obtener el total consolidado del mes.


**Descripción:**

El software registra a los empleados que el usuario desee, calcula la nómina de cada integrante de la agrupación y mostrar la suma total del mes.


**Requisitos:**

La herramienta permite ingresar los siguientes datos de cada empleado:

1.	Identificación
2.	Nombre
3.	Horas trabajadas
4.	Salario por hora


Se calcula la nómina mensual individual de cada empleado mediante la fórmula:

**Nómina = horas trabajadas * salario por hora**

La herramienta es fácil de usar y no requiera conocimientos técnicos avanzados.

**Criterios de aceptación:**

1.	El sistema permite ingresar uno o más empleados.
2.	Para cada empleado válido: Se calcula la nómina individual correctamente y se muestra el valor calculado.
3.	El sistema muestra el total consolidado de la nómina mensual.

**Pseudocódigo**

Inicio 

Real: horas_trabajadas, totalXtrabajador;
Entero: valor_hora, numero_de_trabajadores;

Para`i = 0` hasta`numero_de_trabajadores - 1`, 1
    Imprimir:'Digite el numero de horas que trabajó este mes :'
    Asignar: `horas_trabajadas`
    Imprimir: 'Digite el valor por hora de su salario:'
    Asignar: `valor_hora`
   totalXtrabajador = horas_trabajadas*valor_hora
   Imprimir: 'Su sueldo de este mes:' totalXtrabajador
   totalXtrabajador = 0
    
finPara

Fin


<img width="718" height="901" alt="image" src="https://github.com/user-attachments/assets/f63cbb7a-f46c-4e1b-a01a-a152398e9584" />
<img width="762" height="753" alt="image" src="https://github.com/user-attachments/assets/81676c3a-23f1-495e-a682-b9577d06aeb1" />

