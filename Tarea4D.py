import ast

def longitud(obj):
    if obj is None:
        raise ValueError("Entrada None no válida")
    contador = 0
    for _ in obj:
        contador += 1
    return contador

# --- interacción con usuario ---
raw = input("Introduce una cadena o una lista (ej: hola  o  [1,2,3]): ").strip()
# intentar parsear lista literal
try:
    val = ast.literal_eval(raw)
except Exception:
    # si no es literal, lo tratamos como cadena tal cual
    val = raw

try:
    print("Longitud:", longitud(val))
except ValueError as e:
    print("Error:", e)
except TypeError:
    print("No se puede iterar el objeto que diste; introduce una cadena o una lista.")