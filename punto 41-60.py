def validar_balanceo(expr):
    pila = []
    pares = {')': '(', ']': '[', '}': '{'}
    aperturas = set('([{')
    cierres = set(')]}')

    for i, c in enumerate(expr):
        if c in aperturas:
            pila.append((c, i))
        elif c in cierres:
            if not pila:
                return False, f"Cierre '{c}' sin apertura en posición {i}"
            top, pos = pila.pop()
            if top != pares[c]:
                return False, f"'{c}' en pos {i} no coincide con '{top}' en pos {pos}"
    if pila:
        top, pos = pila[-1]
        return False, f"Apertura '{top}' en pos {pos} sin cerrar"
    return True, "Balanceada correctamente"

def main_balanceo():
    expr = input("Expresión: ")
    ok, msg = validar_balanceo(expr)
    print(f"{'' if ok else ''} {msg}")

main_balanceo()