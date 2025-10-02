def contar_pares(lista):
    """Cuenta y devuelve cuántos elementos pares hay en `lista`. Complejidad O(n)."""
    contador = 0
    for x in lista:
        if x % 2 == 0:
            contador += 1
    return contador

# Ejemplo
if __name__ == "__main__":
    print(contar_pares([1, 2, 3, 4, 6]))  # 3
