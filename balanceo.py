def estan_balanceados(expr: str) -> bool:
    pares = {')': '(', ']': '[', '}': '{'}
    pila = []

    for ch in expr:
        if ch in '([{':
            pila.append(ch)
        elif ch in ')]}':
            if not pila or pila.pop() != pares[ch]:
                return False
    return len(pila) == 0

if __name__ == "__main__":
    print(estan_balanceados("{[()]}"))   # True
    print(estan_balanceados("{[(])}"))   # False
