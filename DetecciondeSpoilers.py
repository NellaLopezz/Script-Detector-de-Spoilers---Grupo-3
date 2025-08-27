# detector_spoilers.py

def detectar_spoilers(texto, palabras_clave):
    texto = texto.lower()
    encontrados = [palabra for palabra in palabras_clave if palabra in texto]
    return encontrados

def main():
    
    palabras_clave = [
        "muere", "final", "asesino", "traición",
        "game of thrones", "breaking bad",
        "darth vader", "avengers", "iron man",

    ]

    print("=== Detector de Spoilers ===")
    opcion = input("¿Quieres analizar un (1) texto manual o (2) archivo de texto? ")

    if opcion == "1":
        texto = input("Ingresa el texto a analizar: ")
    elif opcion == "2":
        ruta = input("Ingresa la ruta del archivo: ")
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                texto = f.read()
        except FileNotFoundError:
            print("No se encontró el archivo.")
            return
    else:
        print("Opción inválida.")
        return

    encontrados = detectar_spoilers(texto, palabras_clave)

    if encontrados:
        print("Posibles spoilers detectados:")
        for palabra in encontrados:
            print(f"- {palabra}")
    else:
        print("No se detectaron spoilers :)")

if __name__ == "__main__":
    main()

