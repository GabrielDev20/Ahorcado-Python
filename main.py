# Juego del Ahorcado - José Gabriel Romero Villacís

import random
import tkinter as tk

PALABRAS = [
    "PERRO", "GATO", "LOBO", "OSO", "TIGRE", "CABALLO",
    "JIRAFA", "DELFIN", "TORTUGA", "CONEJO", "ELEFANTE", "GALLINA",
]
INTENTOS_MAXIMOS = 6
LETRAS = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"

COLOR_FONDO = "#1e1e2e"
COLOR_PANEL = "#313244"
COLOR_TEXTO = "#cdd6f4"
COLOR_AZUL = "#89b4fa"
COLOR_VERDE = "#a6e3a1"
COLOR_ROJO = "#f38ba8"
COLOR_TECLA = "#45475a"

# Cada parte del ahorcado se dibuja cuando el jugador falla.
# Formato: (tipo de figura, coordenadas). Son 6, una por cada intento.
PARTES_MUNECO = [
    ("oval", (150, 60, 190, 100)),      # 1. cabeza
    ("line", (170, 100, 170, 190)),     # 2. cuerpo
    ("line", (170, 120, 140, 160)),     # 3. brazo izquierdo
    ("line", (170, 120, 200, 160)),     # 4. brazo derecho
    ("line", (170, 190, 145, 240)),     # 5. pierna izquierda
    ("line", (170, 190, 195, 240)),     # 6. pierna derecha
]


def elegir_palabra():
    return random.choice(PALABRAS)


def formatear_palabra(palabra, letras_correctas):
    # Ejemplo: palabra 'PERRO' con letras ['P', 'R'] -> 'P _ R R _'
    resultado = []
    for caracter in palabra:
        if caracter in letras_correctas:
            resultado.append(caracter)
        else:
            resultado.append("_")
    return " ".join(resultado)


def es_victoria(palabra, letras_correctas):
    return all(caracter in letras_correctas for caracter in palabra)


def es_letra_valida(texto):
    return len(texto) == 1 and texto.isalpha()


class AppAhorcado:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Juego del Ahorcado")
        self.ventana.geometry("700x780")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg=COLOR_FONDO)

        self.nombre = ""
        self.victorias = 0
        self.derrotas = 0

        self.palabra_secreta = ""
        self.letras_correctas = []
        self.letras_incorrectas = []
        self.intentos = INTENTOS_MAXIMOS
        self.juego_activo = False
        self.botones = {}

        self.ventana.bind("<Key>", self.al_presionar_tecla)

        self.mostrar_pantalla_inicio()

    def limpiar_pantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def mostrar_pantalla_inicio(self):
        self.juego_activo = False
        self.limpiar_pantalla()

        marco = tk.Frame(self.ventana, bg=COLOR_FONDO)
        marco.pack(expand=True)

        tk.Label(marco, text="AHORCADO", font=("Segoe UI", 44, "bold"),
                 bg=COLOR_FONDO, fg=COLOR_AZUL).pack(pady=(0, 5))
        tk.Label(marco, text="Adivina la palabra antes de quedarte sin intentos",
                 font=("Segoe UI", 12), bg=COLOR_FONDO,
                 fg=COLOR_TEXTO).pack(pady=(0, 40))

        tk.Label(marco, text="Ingresa tu nombre:", font=("Segoe UI", 14),
                 bg=COLOR_FONDO, fg=COLOR_TEXTO).pack()

        self.entrada_nombre = tk.Entry(marco, font=("Segoe UI", 16),
                                       justify="center", width=20,
                                       bg=COLOR_PANEL, fg=COLOR_TEXTO,
                                       insertbackground=COLOR_TEXTO,
                                       relief="flat")
        self.entrada_nombre.pack(pady=10, ipady=6)
        self.entrada_nombre.focus()
        self.entrada_nombre.bind("<Return>", lambda evento: self.comenzar())

        self.etiqueta_error = tk.Label(marco, text="", font=("Segoe UI", 11),
                                       bg=COLOR_FONDO, fg=COLOR_ROJO)
        self.etiqueta_error.pack()

        tk.Button(marco, text="JUGAR", font=("Segoe UI", 16, "bold"),
                  bg=COLOR_AZUL, fg=COLOR_FONDO, activebackground=COLOR_VERDE,
                  relief="flat", padx=40, pady=8, cursor="hand2",
                  command=self.comenzar).pack(pady=20)

    def comenzar(self):
        nombre = self.entrada_nombre.get().strip()
        if nombre == "":
            self.etiqueta_error.config(text="Escribe tu nombre para continuar")
            return
        self.nombre = nombre
        self.iniciar_partida()

    def iniciar_partida(self):
        self.palabra_secreta = elegir_palabra()
        self.letras_correctas = []
        self.letras_incorrectas = []
        self.intentos = INTENTOS_MAXIMOS
        self.juego_activo = True
        self.botones = {}

        self.limpiar_pantalla()
        self.construir_pantalla_juego()
        self.actualizar_pantalla()

    def construir_pantalla_juego(self):
        encabezado = tk.Frame(self.ventana, bg=COLOR_FONDO)
        encabezado.pack(fill="x", padx=25, pady=(15, 0))
        tk.Label(encabezado, text=f"Jugador: {self.nombre}",
                 font=("Segoe UI", 13, "bold"), bg=COLOR_FONDO,
                 fg=COLOR_TEXTO).pack(side="left")
        self.etiqueta_marcador = tk.Label(encabezado, text="",
                                          font=("Segoe UI", 13),
                                          bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.etiqueta_marcador.pack(side="right")

        self.lienzo = tk.Canvas(self.ventana, width=260, height=290,
                                bg=COLOR_PANEL, highlightthickness=0)
        self.lienzo.pack(pady=15)

        self.etiqueta_palabra = tk.Label(self.ventana, text="",
                                         font=("Courier New", 34, "bold"),
                                         bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.etiqueta_palabra.pack(pady=5)

        self.etiqueta_intentos = tk.Label(self.ventana, text="",
                                          font=("Segoe UI", 13, "bold"),
                                          bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.etiqueta_intentos.pack()
        self.etiqueta_incorrectas = tk.Label(self.ventana, text="",
                                             font=("Segoe UI", 12),
                                             bg=COLOR_FONDO, fg=COLOR_ROJO)
        self.etiqueta_incorrectas.pack(pady=3)
        self.etiqueta_mensaje = tk.Label(self.ventana,
                                         text="Elige una letra para empezar",
                                         font=("Segoe UI", 13),
                                         bg=COLOR_FONDO, fg=COLOR_AZUL)
        self.etiqueta_mensaje.pack(pady=8)

        teclado = tk.Frame(self.ventana, bg=COLOR_FONDO)
        teclado.pack(pady=5)
        for posicion, letra in enumerate(LETRAS):
            boton = tk.Button(teclado, text=letra, width=3,
                              font=("Segoe UI", 12, "bold"),
                              bg=COLOR_TECLA, fg=COLOR_TEXTO,
                              activebackground=COLOR_AZUL, relief="flat",
                              cursor="hand2",
                              command=lambda l=letra: self.adivinar(l))
            boton.grid(row=posicion // 9, column=posicion % 9, padx=2, pady=2)
            self.botones[letra] = boton

        self.boton_nueva = tk.Button(self.ventana, text="JUGAR DE NUEVO",
                                     font=("Segoe UI", 14, "bold"),
                                     bg=COLOR_VERDE, fg=COLOR_FONDO,
                                     activebackground=COLOR_AZUL,
                                     relief="flat", padx=30, pady=6,
                                     cursor="hand2",
                                     command=self.iniciar_partida)

    def al_presionar_tecla(self, evento):
        if not self.juego_activo:
            return
        letra = evento.char.upper()
        if es_letra_valida(letra):
            self.adivinar(letra)

    def adivinar(self, letra):
        if not self.juego_activo:
            return
        # Ignora teclas que no estén en el teclado o letras ya usadas
        if letra not in self.botones:
            return
        if letra in self.letras_correctas or letra in self.letras_incorrectas:
            self.etiqueta_mensaje.config(
                text="Ya usaste esa letra. Intenta con otra", fg=COLOR_ROJO)
            return

        if letra in self.palabra_secreta:
            self.letras_correctas.append(letra)
            self.botones[letra].config(state="disabled", bg=COLOR_VERDE,
                                       disabledforeground=COLOR_FONDO)
            self.etiqueta_mensaje.config(
                text="¡Correcto! La letra está en la palabra", fg=COLOR_VERDE)
        else:
            self.letras_incorrectas.append(letra)
            self.intentos = self.intentos - 1
            self.botones[letra].config(state="disabled", bg=COLOR_ROJO,
                                       disabledforeground=COLOR_FONDO)
            self.etiqueta_mensaje.config(
                text="¡Incorrecto! La letra no está en la palabra",
                fg=COLOR_ROJO)

        self.actualizar_pantalla()

        if es_victoria(self.palabra_secreta, self.letras_correctas):
            self.terminar_partida(gano=True)
        elif self.intentos == 0:
            self.terminar_partida(gano=False)

    def terminar_partida(self, gano):
        self.juego_activo = False
        for boton in self.botones.values():
            boton.config(state="disabled")

        if gano:
            self.victorias = self.victorias + 1
            self.etiqueta_mensaje.config(
                text=f"¡FELICIDADES {self.nombre.upper()}, HAS GANADO!",
                fg=COLOR_VERDE)
        else:
            self.derrotas = self.derrotas + 1
            self.etiqueta_palabra.config(
                text=" ".join(self.palabra_secreta), fg=COLOR_ROJO)
            self.etiqueta_mensaje.config(
                text=f"¡PERDISTE! La palabra era {self.palabra_secreta}",
                fg=COLOR_ROJO)

        self.actualizar_marcador()
        self.boton_nueva.pack(pady=12)

    def actualizar_pantalla(self):
        self.etiqueta_palabra.config(
            text=formatear_palabra(self.palabra_secreta, self.letras_correctas),
            fg=COLOR_TEXTO)
        self.etiqueta_intentos.config(
            text=f"Intentos restantes: {self.intentos} / {INTENTOS_MAXIMOS}")
        if self.letras_incorrectas:
            self.etiqueta_incorrectas.config(
                text="Letras incorrectas: " + ", ".join(self.letras_incorrectas))
        else:
            self.etiqueta_incorrectas.config(text="Letras incorrectas: ninguna")
        self.actualizar_marcador()
        self.dibujar_ahorcado()

    def actualizar_marcador(self):
        self.etiqueta_marcador.config(
            text=f"Victorias: {self.victorias}   Derrotas: {self.derrotas}")

    def dibujar_ahorcado(self):
        self.lienzo.delete("all")
        self.lienzo.create_line(30, 270, 230, 270, width=5, fill=COLOR_TEXTO)
        self.lienzo.create_line(70, 270, 70, 30, width=5, fill=COLOR_TEXTO)
        self.lienzo.create_line(70, 30, 170, 30, width=5, fill=COLOR_TEXTO)
        self.lienzo.create_line(170, 30, 170, 60, width=3, fill=COLOR_TEXTO)

        # Partes del cuerpo: una por cada error cometido
        errores = INTENTOS_MAXIMOS - self.intentos
        for tipo, coordenadas in PARTES_MUNECO[:errores]:
            if tipo == "oval":
                self.lienzo.create_oval(*coordenadas, width=4, outline=COLOR_ROJO)
            else:
                self.lienzo.create_line(*coordenadas, width=4, fill=COLOR_ROJO)


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AppAhorcado(ventana)
    ventana.mainloop()