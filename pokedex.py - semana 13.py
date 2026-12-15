#Reto semanal - Semana 13
#Resiliencia y control de errores

#Ciclo principal del programa
while True: #while True: crea un ciclo infinito

    try:
        #Menú principal
        print("\n==== POKEDEX ====")
        print("1. Buscar un Pokémon")
        print("2. Salir")

        opcion = input("Selecciona una opción (1 o 2): ")

        #Opción para buscar un Pokémon
        if opcion == "1":

            #Solicita el nombre de un Pokémon
            nombre = input("\nIngresa el nombre de un Pokémon: ")

            #Valida que el usuario no deje el espacio vacío
            if nombre.strip() == "": #strip(): elimina los espacios en blanco
                raise ValueError("El nombre del Pokémon no puede estar vacío.") #raise ValueError: genera un error personalizado

            #Valida que el nombre no sea un número
            if nombre.isdigit(): #isdigit(): comprueba si contiene solo números
                raise ValueError("El nombre del Pokémon no puede ser un número.")

            #Valida que no existan caracteres especiales
            if not nombre.replace(" ", "").isalpha(): #isalpha(): comprueba si contiene letras
                raise ValueError("El nombre del Pokémon no puede contener caracteres especiales.")

            #Muestra el nombre ingresado
            print(f"\nPokémon ingresado: {nombre}")

        #Opción para salir
        elif opcion == "2":
            print("\nGracias por utilizar la Pokedex.")
            break #Break: termina el ciclo

        #Opción incorrecta
        else:
            print("\nOpción inválida. Por favor, selecciona 1 o 2.")

    except ValueError as error:
        print(f"\nError: {error}")

    except KeyboardInterrupt: #KeyboardInterrupt: captura la interrupción del usuario
        print("\n\nPrograma interrumpido por el usuario.")
        break #Break: termina el ciclo