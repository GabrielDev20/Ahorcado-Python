import random

print ("======================")
print (" BIENVENIDO AL JUEGO")
print ("======================")

nombre=input("Ingresa tu nombre: ")

print (f"¡Bienvenido al Juego, {nombre}!")

palabras= ["ALEMANIA", "ESPAÑA", "COMPUTADORA", "DISPOSITIVO", "RIOCENTRO"]

palabra_secreta= random.choice(palabras)
letras_correctas= []
intentos= 6
for caracter in palabra_secreta:
    print("_", end=" ")

print()

while intentos > 0:
    letra=input("Ingresa una letra: ").upper()
    if len(letra) != 1 or not letra.isalpha():
        print("Ingresa solamente una letra válida")
        continue
    if letra in letras_correctas:
        print("Ya ingresaste esa letra. Intenta con otra")
        continue
    if letra in palabra_secreta:
        print("¡Correcto! La letra está en la palabra")
        letras_correctas.append(letra)
        print(letras_correctas)
    else:
        print("¡Incorrecto! La letra no está en la palabra")
        intentos = intentos - 1
        print(f"Te quedan {intentos} intentos")
    for caracter in palabra_secreta:
        if caracter in letras_correctas:
            print(caracter, end=" ")
        else:
            print("_", end=" ")

    print()

    if all(letra in letras_correctas for letra in palabra_secreta):
        print("¡FELICIDADES, HAS GANADO!")
        break