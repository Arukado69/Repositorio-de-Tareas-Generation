import ast

def max_min_sin_builtin(lista):
    if lista is None:
        raise ValueError("Entrada None no válida")
    if not lista:
        return None
    max_actual = lista[0]
    min_actual = lista[0]
    i = 1
    while i < len(lista):
        x = lista[i]
        if x > max_actual:
            max_actual = x
        if x < min_actual:
            min_actual = x
        i += 1
    return max_actual, min_actual

# --- interacción con usuario ---
raw = input("Introduce números separados por espacios o comas (ej: 3 1 4 2 o 3,1,4,2 o [3,1,4,2]): ").strip()
try:
    datos = ast.literal_eval(raw)
    if isinstance(datos, (list, tuple)):
        lista = list(datos)
    else:
        lista = [datos]
except Exception:
    if raw == "":
        lista = []
    else:
        sep = "," if "," in raw else None
        if sep:
            parts = [p.strip() for p in raw.split(",") if p.strip() != ""]
        else:
            parts = [p.strip() for p in raw.split() if p.strip() != ""]
        lista = []
        for p in parts:
            try:
                lista.append(int(p))
            except Exception:
                try:
                    lista.append(float(p))
                except Exception:
                    # si no es número, lo dejamos tal cual (pero puede fallar al comparar)
                    lista.append(p)

res = max_min_sin_builtin(lista)
print("Resultado:", res)