# Ahorcado-Python
Juego interactivo de adivinanza de palabras desarrollado en Python
uego del Ahorcado

Proyecto Integrador - Ingeniería en Software, Universidad Internacional del Ecuador (UIDE)

Integrantes
José Gabriel Romero Villacís
Fecha

11 de diciembre de 2026

Objetivo del sistema

Desarrollar un juego del ahorcado con interfaz gráfica en Python, aplicando estructuras lógicas (condicionales y repetitivas), organización clara del código y control de versiones con GitHub. El programa parte de los diagramas de funcionalidad y de arquitectura diseñados en las primeras semanas del curso.

Descripción de funcionalidades
Pantalla de inicio: el jugador ingresa su nombre, que se valida para que no quede vacío.


Palabra secreta aleatoria: el programa elige al azar una palabra de una lista de animales.

Teclado en pantalla y teclado físico: el jugador puede elegir letras con el mouse o escribiéndolas.

Seis intentos: cada letra incorrecta resta un intento y dibuja una parte del ahorcado.

Validación de jugadas: una letra ya usada no vuelve a restar intentos.

Retroalimentación visual: las letras correctas se marcan en verde y las incorrectas en rojo, junto con el contador de intentos y la lista de letras falladas.

Victoria y derrota: al terminar se muestra el resultado y, si pierde, se revela la palabra secreta.

Marcador y nueva partida: se llevan las victorias y derrotas de la sesión y se puede jugar de nuevo sin cerrar el programa.

Tecnologías
Python 3
tkinter (incluido con Python)
GitHub para el control de versiones
Cómo ejecutarlo
python main.py
Contenido del repositorio
main.py: código completo del juego.
Diagrama_Flujo_Ahorcado.rap: diagrama de flujo realizado en RAPTOR.
Diagrama de casos de uso y diagrama de arquitectura del sistema.
