#Reto semanal - Semana 14
#Persistencia en el File System

#Importación de librerías
import os #os: Permite interactuar con el sistema operativo
import json #json: Permite trabajar con datos en formato JSON

# Función para verificar y crear la carpeta
def crear_carpeta(): #def: Define una función llamada 'crear_carpeta'

    #Comprueba si la carpeta existe
    if not os.path.exists("pokedex"): #os.path: Comprueba si la ruta especificada existe
      
        #Si no existe, la crea
        os.makedirs("pokedex") #os.makedirs: Crea la carpeta especificada y cualquier carpeta intermedia necesaria

        print("Carpeta 'pokedex' creada.")

    else:
        print("La carpeta 'pokedex' ya existe.")

#Diccionario con los datos de un Pokémon
pokemon = {
    "nombre": "Gengar",
    "peso": 40.5,
    "altura": 1.5,
    "tipo": "Fantasma/Veneno",
    "nivel": 50
}

# Función para guardar los datos del Pokémon
def guardar_pokemon(datos):

    #Crear la ruta del archivo JSON
    ruta = os.path.join("pokedex", "pokemon_prueba.json") #os.path.join: Une la carpeta 'pokedex' con el nombre del archivo 'pokemon.json'

    #Abre el archivo para escribir los datos
    with open(ruta, "w", encoding="utf-8") as archivo: #open: Abre el archivo en modo escritura y con codificación UTF-8

        #Guarda el diccionario en formato JSON
        json.dump(datos, archivo, indent=4, ensure_ascii=False) #json.dump: Escribe los datos en formato JSON en el archivo con una indentación de 4 espacios #indent=4: Indenta el JSON con 4 espacios para mejorar la legibilidad #ensure_ascii=False: Permite que los caracteres especiales se guarden correctamente

    print("Pokémon guardado correctamente.")

#Ejecución del programa
crear_carpeta() #Llama a la función 'crear_carpeta' para verificar y crear la carpeta
guardar_pokemon(pokemon) #Llama a la función 'guardar_pokemon' para guardar