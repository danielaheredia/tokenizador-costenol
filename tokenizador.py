# ==============================================
# SCRIPT - ANALIZADOR LEXICO (TOKENIZADOR)
# Lenguaje: Costenol
# Proyecto: Compilador Coste-ol
# Fase: Primera parte del compilador
# Descripcion: Descompone una linea de codigo
#              en Tokens de izquierda a derecha
# ==============================================

import re
import tkinter as tk

# -- DEFINICION DE TOKENS -----------------------------------------------

PALABRAS_RESERVADAS = {
    "Entero":  "TIPO",
    "Real":    "TIPO",
    "Texto":   "TIPO",
    "Logico":  "TIPO",
    "Captura": "FUNCION",
    "Mensaje": "FUNCION",
}

PATRONES_TOKENS = [
    ("CADENA",      r'"[^"]*"'),
    ("REAL",        r'\d+,\d+'),
    ("ENTERO",      r'\d+'),
    ("ID",          r'[A-Za-z_][A-Za-z0-9_]*'),
    ("PLUS",        r'\+'),
    ("MINUS",       r'-'),
    ("TIMES",       r'\*'),
    ("DIVIDE",      r'/'),
    ("ASSIGN",      r'='),
    ("PUNTO",       r'\.'),
    ("PAREN_A",     r'\('),
    ("PAREN_C",     r'\)'),
    ("PUNTOYCOMA",  r';'),
    ("ESPACIO",     r'[ \t]+'),
]

REGEX_MASTER = re.compile(
    '|'.join('(?P<' + nombre + '>' + patron + ')' for nombre, patron in PATRONES_TOKENS)
)

# -- FUNCION TOKENIZAR --------------------------------------------------

def tokenizar(linea_codigo):
    tokens_encontrados = []
    errores = []
    pos = 0

    while pos < len(linea_codigo):
        match = REGEX_MASTER.match(linea_codigo, pos)

        if match:
            tipo = match.lastgroup
            valor = match.group()

            if tipo == "ESPACIO":
                pos = match.end()
                continue

            if tipo == "ID":
                if valor in PALABRAS_RESERVADAS:
                    tipo = PALABRAS_RESERVADAS[valor]

            tokens_encontrados.append({
                "tipo":    tipo,
                "valor":   valor,
                "columna": pos + 1
            })
            pos = match.end()

        else:
            caracter = linea_codigo[pos]
            mensaje_error = (
                "Error lexico: el caracter '" + caracter + "' no es valido (columna " + str(pos + 1) + ")"
            )
            errores.append(mensaje_error)
            pos += 1

    return tokens_encontrados, errores

# -- INTERFAZ -----------------------------------------------------------

def analizar():
    linea = entrada.get().strip()
    salida.config(state="normal")
    salida.delete("1.0", tk.END)

    if not linea:
        salida.insert(tk.END, "Ingresa una linea de codigo.")
        salida.config(state="disabled")
        return

    tokens, errores = tokenizar(linea)

    for i, tok in enumerate(tokens, 1):
        salida.insert(tk.END, str(i) + ".  TOKEN: " + tok["tipo"] + "   VALOR: " + tok["valor"] + "   COLUMNA: " + str(tok["columna"]) + "\n")

    if errores:
        salida.insert(tk.END, "\n")
        for err in errores:
            salida.insert(tk.END, err + "\n")

    salida.config(state="disabled")

def limpiar():
    entrada.delete(0, tk.END)
    salida.config(state="normal")
    salida.delete("1.0", tk.END)
    salida.config(state="disabled")

# -- VENTANA ------------------------------------------------------------

ventana = tk.Tk()
ventana.title("Tokenizador Costenol")
ventana.geometry("600x420")
ventana.resizable(False, False)
ventana.configure(bg="white")

tk.Label(ventana, text="Tokenizador - Lenguaje Costenol", bg="white", font=("Arial", 13, "bold")).pack(pady=(20, 10))

tk.Label(ventana, text="Linea de codigo:", bg="white", font=("Arial", 10)).pack()

entrada = tk.Entry(ventana, width=60, font=("Arial", 11), relief="solid")
entrada.pack(pady=(4, 10), ipady=4)
entrada.bind("<Return>", lambda e: analizar())

frame_botones = tk.Frame(ventana, bg="white")
frame_botones.pack(pady=(0, 10))

tk.Button(frame_botones, text="Analizar", command=analizar, font=("Arial", 10), width=12).pack(side="left", padx=6)
tk.Button(frame_botones, text="Limpiar", command=limpiar, font=("Arial", 10), width=12).pack(side="left", padx=6)

tk.Label(ventana, text="Resultado:", bg="white", font=("Arial", 10)).pack()

salida = tk.Text(ventana, height=12, width=68, font=("Arial", 10), relief="solid", state="disabled")
salida.pack(pady=(4, 20), padx=20)

ventana.mainloop()