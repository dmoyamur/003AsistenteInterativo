import random
from difflib import get_close_matches

usuario = "Diana"
clave = "12345"
intentos = 0
datos_personales = {"Nombre":["Diana","María"],"Ciudad":["Madrid","Facatativá"], "año_nacim":[1983,1973], "color":["Azul","Verde"]}

saludos = [
    "Hola, Hola, Bienvenid@",
    "Hello, arranquemos..",
    "Buenos días ",
    "Super verte de nuevo por aquí",
    "Hey!!!, que bueno tenerte aquí de nuevo",
    "Súper, ya que estas aquí, hablemos",
    
]

repuestas={
    "color":"Estos son los colores favoritos: ",
    "color favorito": "Estos son los colores favoritos: ",
    }

while intentos < 3:
    usu_ingreso = input("Ingrese su usuario: ")
    cla_ingreso = input("Ingrese su clave: ")
    intentos +=1

    if usu_ingreso == usuario and cla_ingreso == clave:
        print("\n",random.choice(saludos), usuario)
        ingreso = "concedido"
        break
    else:
        intentos_restantes = 3-intentos
        if intentos_restantes>0:
            print("Usuario o contraseña inválidos. Intente nuevamente")
        else:
            print("Usuario Bloqueado, contacte al administrador")



if ingreso=="concedido":
    while True:
        print("""\n              -- M E N U  P R I N C I P A L --
                1. Ver Información
                2. Agregar Datos
                3. Eliminar Datos
                4. Realizar Cálculos
                5. SALIR
                """)
    
        principal = input("Seleccione una opcion: ")

        if principal=="1":
            print(f"Los datos registrados son:", (datos_personales))

        elif principal == "2":
            nombre1 = input("Ingrese el nuevo nombre: ")
            datos_personales["Nombre"].append(nombre1)
            ciudad1 = input("Ingrese la ciudad: ")
            datos_personales["Ciudad"].append(ciudad1)
            año_nacim1 = input("Ingrese el año de nacimiento: ")
            datos_personales["año_nacim"].append(año_nacim1)
            color1 = input("Ingrese el color favorito: ")
            datos_personales["color"].append(color1)
            print ("Dato ingresado correctamente.\n. Esta es la nueva lista: ")
            print (datos_personales)
    
        elif principal == "3":
            print ("Estos son los datos actuales \n ",datos_personales)
            borrar=input("Ingrese el nombre a borrar: ")
            if borrar in datos_personales["Nombre"]:
                posicion = datos_personales["Nombre"].index(borrar)
                datos_personales["Nombre"].pop(posicion)
                datos_personales["Ciudad"].pop(posicion)
                datos_personales["año_nacim"].pop(posicion)
            else:
                print ("Por favor validar, ",borrar," no es un nombre válido en la base de datos.")
            
            print ("Dato eliminado correctamente.\n Estos son los datos actualizados: \n",[datos_personales])
    
        elif principal == "4":
            año_actual = int(input("Para conocer la edad de los usuarios registrados, por favor ingrese el año actual: "))
            for i in range(len(datos_personales["Nombre"])):
                edad = año_actual- int(datos_personales["año_nacim"][i])
                print("La edad de ",datos_personales["Nombre"][i], " es: ",edad," años")
    
        elif principal == "5":
            print("Saliendo del programa...")
            quit()
        
