# Tokenizador - Lenguaje Costeñol

Primera parte del compilador del lenguaje Costeñol.

## Descripción
Script que descompone una línea de código en tokens de izquierda 
a derecha, identificando el tipo de token, su valor y la columna 
donde se encuentra.

## Tokens reconocidos
- TIPO: Entero, Real, Texto, Logico
- FUNCION: Captura, Mensaje
- ID: identificadores de variables
- CADENA: texto entre comillas
- ENTERO: números enteros
- REAL: números reales (con coma)
- Operadores: + - * / =
- PUNTO, PAREN_A, PAREN_C, PUNTOYCOMA

## Ejemplos de líneas válidas
- nombre Texto;
- suma=num1+(num2*num3);
- Mensaje.Texto("Hola");
- asis=Captura.Logico();
- pi=3,1416;

## Requisitos
- Python 3.x
- tkinter (viene incluido con Python)

## Cómo ejecutar
1. Descargar el archivo tokenizador.py
2. Abrir una terminal en la carpeta donde está el archivo
3. Ejecutar el siguiente comando:

   python tokenizador.py
4. Se abrirá una ventana donde puedes ingresar una línea de código
5. Presiona Analizar o Enter para ver los tokens

## Integrantes
Angie Fuentes
Daniela Heredia
Wilderman Betancourt
Alejandro Payares
