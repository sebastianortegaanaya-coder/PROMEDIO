def CalcularPromediodeEdad():
    Cantidad_Salones = int(input("Digite la cantidad de salones "))
    Suma_Edades = 0
    Total_Estudiantes = 0
    contador1 = 0

    while contador1 < Cantidad_Salones:
        Cantidad_Estudiantes = int(input("Digite la cantidad de estudiantes "))
        contador1 += 1
        contador2 = 0

        while contador2 < Cantidad_Estudiantes:
            Edad = float(input("Digite la edad del estudiante "))
            Suma_Edades += Edad
            Total_Estudiantes += 1
            contador2 += 1


    Promedio_de_Edades=Suma_Edades/Cantidad_Estudiantes
    print(Promedio_de_Edades)

CalcularPromediodeEdad()