def es_palindromo(frase):
    limpia = frase.lower().replace(" ", "")
    return limpia == limpia[::-1]

def son_anagramas(p1, p2):
    return sorted(p1.lower().replace(" ", "")) == sorted(p2.lower().replace(" ", ""))

def main_palindromos():
    frase = input("Ingrese una palabra o frase: ")
    if es_palindromo(frase):
        print(f"'{frase}' ES palíndroma.")
    else:
        print(f"'{frase}' NO es palíndroma.")
    
    p1 = input("\nPrimera palabra: ")
    p2 = input("Segunda palabra: ")
    if son_anagramas(p1, p2):
        print(f"'{p1}' y '{p2}' SON anagramas.")
    else:
        print(f"'{p1}' y '{p2}' NO son anagramas.")

main_palindromos()