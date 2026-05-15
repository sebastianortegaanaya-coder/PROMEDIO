def CalcularPromediodeEdad()
    Cantidad_Alumnos=int(input("Digite la cantidad de alumnos"))
    Suma_Notas=0
    for i in range (1,Cantidad_Alumnos+1):
        Edad=input("Digite la edad del alumno")
        Suma_de_edades=Suma_de_edades+Edad
   
     Promedio_Edad=Suma_de_edades/Cantidad_Alumnos
    
CalcularPromediodeEdad