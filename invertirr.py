def invertir_con_pila(lista):
    pila = []
    for x in lista:
        pila.append(x)
    invertida = []
    while pila:
        invertida.append(pila.pop())
    return invertida

if __name__ == "__main__":
    print(invertir_con_pila([1, 2, 3, 4]))  # [4, 3, 2, 1]
