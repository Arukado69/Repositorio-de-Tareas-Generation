def eliminar_duplicados(lista):
    resultado = []
    vistos = set()  # guarda los valores que ya han aparecido

    for elemento in lista:
        if elemento not in vistos:
            resultado.append(elemento)  # lo agregamos solo la primera vez
            vistos.add(elemento)        # lo marcamos como visto

    return resultado

# Prueba rápida
valores = [3, 1, 3, 2, 1]
print(eliminar_duplicados(valores))