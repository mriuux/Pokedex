# Reto Semanal - Semana 13
## Resiliencia y Control de Errores

### Descripción
Este proyecto consiste en desarrollar un programa en Python que simula un menú de búsqueda de una Pokédex. Su objetivo principal es aplicar el manejo de excepciones y el control de errores para evitar que el programa se interrumpa ante entradas incorrectas del usuario.

### Tecnologías utilizadas
- Python 3
- Visual Studio Code
- Git y GitHub

### Funcionamiento
El programa cuenta con un menú principal que permite realizar las siguientes acciones:

1. Buscar un Pokémon ingresando su nombre.
2. Salir del programa.

Durante la búsqueda, el sistema realiza diferentes validaciones para comprobar que el nombre ingresado sea correcto.

### Validaciones implementadas
- Evita que el usuario ingrese un nombre vacío.
- Comprueba que el nombre no sea únicamente numérico.
- Evita el uso de caracteres especiales.
- Utiliza bloques "try-except" para controlar errores.
- Captura interrupciones del teclado mediante "KeyboardInterrupt".
- Muestra mensajes personalizados cuando se presentan errores.

### Instrucciones de ejecución
1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Ejecutar el archivo "pokedex.py".
4. Seleccionar una opción del menú.
5. Seguir las instrucciones que aparecen en pantalla.

### Reflexión
Con este proyecto aprendí la importancia del manejo de excepciones en Python mediante los bloques "try-except". También reforcé el uso de validaciones para controlar las entradas del usuario y evitar interrupciones inesperadas durante la ejecución de un programa.

Este ejercicio me permitió comprender cómo desarrollar programas más resistentes y mejorar la experiencia del usuario mediante mensajes de error claros y personalizados.
