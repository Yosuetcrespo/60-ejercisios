import re

def extraer_entidades(texto):
    patrones = {
        "Fechas": r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b",
        "Correos": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4}\b",
        "URLs": r"https?://[^\s]+",
    }
    for categoria, patron in patrones.items():
        hallazgos = re.findall(patron, texto)
        print(f"\n{categoria}: {len(hallazgos)}")
        for h in hallazgos:
            print(f"  • {h}")

def main_regex():
    print("Ingrese el texto (termina con línea vacía):")
    lineas = []
    while True:
        l = input()
        if l == "":
            break
        lineas.append(l)
    extraer_entidades("\n".join(lineas))

main_regex()