# Enunciado del ejercicio: 
Se te ha encargado el desarrollo de una aplicación de software para una compañía que necesita calcular la Nómina mensual de sus empleados.
Y a continuación desarrollaremos el método de pago de un conjunto de música vallenata.
El contador paga a los músicos según el número de horas trabajadas y el salario por hora acordado con cada uno.La aplicación debe registrar la identificación y el nombre de cada músico, las horas trabajadas durante el mes (presentaciones y ensayos) y el salario por hora acordado.

**Nómina mensual de un conjunto musical**

**Aclaraciones:**

•	Tanto el número de horas trabajadas como el salario por hora pueden variar dependiendo la jerarquía de cada músico.

NOTA: Todos en el conjunto trabajan la misma cantidad de horas, sin excepción.

•	El cálculo que hará el contador de la agrupación corresponde únicamente al valor bruto mensual (sin deducciones ni impuestos).

Él calcula el salario por hora de cada integrante, y luego se suman todas las cantidades a pagar.

•	La aplicación solo calcula el valor de la nómina de un único mes.

El cálculo anterior es el valor de la nómina de un solo mes.




## Historia de usuario ##

**Título:** Nómina mensual de un conjunto musical

**Como:** Contador del conjunto.

**Quiero:** Ingresar -> Identificación, nombre/músico, horas trabajadas y salario por hora.
 
**Para:** Calcular automáticamente la nómina mensual individual de cada integrante de la agrupación y obtener el total consolidado del mes.


**Descripción:**

El software registra a los integrantes que el contador desee, calcula la nómina de cada integrante de la agrupación y muestra la suma total del mes.


**Requisitos:**

La herramienta permite ingresar los siguientes datos de cada empleado:

1.	Identificación
2.	Nombre/Qué músico es
3.	Horas trabajadas
4.	Salario por hora


Se calcula la nómina mensual individual de cada músico mediante la fórmula:

**Nómina = horas trabajadas * salario por hora**

La herramienta es fácil de usar y no requiera conocimientos técnicos avanzados.

**Criterios de aceptación:**

1.	El sistema permite ingresar uno o más empleados(pueden existir más o menos músicos en la agrupación).
2.	Para cada integrante válido: Se calcula la nómina individual correctamente y se muestra el valor calculado.
3.	El sistema muestra el total consolidado de la nómina mensual.

**Diagrama UML**

<img width="1444" height="728" alt="image" src="https://github.com/user-attachments/assets/24515938-92ef-4beb-ad0a-65732e072597" />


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


**DIAGRAMA DE FLUJO**

<img width="852" height="917" alt="image" src="https://github.com/user-attachments/assets/5f4f31be-19dd-480c-9b1a-f9773682886f" />
<img width="850" height="917" alt="image" src="https://github.com/user-attachments/assets/95688305-4b92-40dd-8749-b4197fbc05b1" />

