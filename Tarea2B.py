def es_palindromo(s):
    if s is None:
        raise ValueError("Entrada None no válida")
    limpio_chars = []
    for ch in s:
        if ch.isalnum():
            limpio_chars.append(ch.lower())
    i = 0
    j = len(limpio_chars) - 1
    while i < j:
        if limpio_chars[i] != limpio_chars[j]:
            return False
        i += 1
        j -= 1
    return True

# --- interacción con usuario ---
texto = input("Introduce la cadena a comprobar (ej: 'A man, a plan, a canal: Panama'): ")
try:
    es = es_palindromo(texto)
    print(f"¿Es palíndromo? {es}")
except ValueError as e:
    print("Error:", e)