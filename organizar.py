import os

def organizar():
    archivos = os.listdir()
    for archivo in archivos:
        if archivo.endswith(".txt"):
            print(f"Archivo encontrado: {archivo}")

organizar()