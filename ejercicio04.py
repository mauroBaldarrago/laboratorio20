def normalizar(lista, modo):
    datos = lista[:]  

    if modo not in ["minmax", "zscore", "unit"]:
        print("Modo no válido. Use minmax, zscore o unit.")
        return None

    if modo == "minmax":
        minimo = min(datos)
        maximo = max(datos)
        rango = maximo - minimo

        if rango == 0:
            return [0 for _ in datos]

        return [(x - minimo) / rango for x in datos]

    elif modo == "zscore":
        media = sum(datos) / len(datos)
        var = sum((x - media) ** 2 for x in datos) / len(datos)
        desviacion = var ** 0.5

        if desviacion == 0:
            return [0 for _ in datos]

        return [(x - media) / desviacion for x in datos]

    elif modo == "unit":
        norma = (sum(x ** 2 for x in datos)) ** 0.5

        if norma == 0:
            return [0 for _ in datos]

        return [x / norma for x in datos]


while True:

    entrada = input("Ingrese los valores separados por espacio: ")
    valores = [float(x) for x in entrada.split()]

    print("\nElija el modo de normalización")
    modo = input("Ingrese minmax, zscore o unit: ").lower().strip()

    resultado = normalizar(valores, modo)

    if resultado is not None:
        print("\nOriginal:", valores)
        print("Normalizado:", resultado)

    continuar = input("\n¿Desea normalizar otro conjunto de datos? (s/n): ").lower()
    if continuar != "s":
        print("Programa finalizado.")
        break
