import numpy as np

def normalizar(lista, modo):
    datos = np.array(lista, dtype=float)

    if modo not in ["minmax", "zscore", "unit"]:
        print("Modo no válido. Use minmax, zscore o unit.")
        return None

    if modo == "minmax":
        minimo = np.min(datos)
        maximo = np.max(datos)
        rango = maximo - minimo

        if rango == 0:
            return np.zeros_like(datos)

        return (datos - minimo) / rango

    elif modo == "zscore":
        media = np.mean(datos)
        desviacion = np.std(datos)

        if desviacion == 0:
            return np.zeros_like(datos)

        return (datos - media) / desviacion

    elif modo == "unit":
        norma = np.linalg.norm(datos)

        if norma == 0:
            return np.zeros_like(datos)

        return datos / norma


while True:

    entrada = input("Ingrese los valores separados por espacio: ")
    valores = [float(x) for x in entrada.split()]

    print("\nElija el modo de normalización")
    modo = input("Ingrese minmax, zscore o unit: ").lower().strip()

    resultado = normalizar(valores, modo)

    if resultado is not None:
        print("\nOriginal:", valores)
        print("Normalizado:", resultado.tolist())

    continuar = input("\n¿Desea normalizar otro conjunto de datos? (s/n): ").lower()
    if continuar != "s":
        print("Programa finalizado.")
        break
