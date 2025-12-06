while True:

    while True:
        N = int(input("Ingrese un número N que sea mayor o igual a 3: "))
        if N >= 3:
            break
        print("Error: N debe ser al menos 3.")

    matriz = [[0] * N for _ in range(N)]

    num = 1
    inicio_fila = 0
    fin_fila = N - 1
    inicio_col = 0
    fin_col = N - 1

    while inicio_fila <= fin_fila and inicio_col <= fin_col:

        for col in range(inicio_col, fin_col + 1):
            matriz[inicio_fila][col] = num
            num += 1
        inicio_fila += 1

        for fila in range(inicio_fila, fin_fila + 1):
            matriz[fila][fin_col] = num
            num += 1
        fin_col -= 1

        if inicio_fila <= fin_fila:
            for col in range(fin_col, inicio_col - 1, -1):
                matriz[fin_fila][col] = num
                num += 1
            fin_fila -= 1

        if inicio_col <= fin_col:
            for fila in range(fin_fila, inicio_fila - 1, -1):
                matriz[fila][inicio_col] = num
                num += 1
            inicio_col += 1

    print("\nMatriz en espiral:")
    for fila in matriz:
        for valor in fila:
            print(str(valor).rjust(3), end=" ")
        print()

    continuar = input("\n¿Desea generar otra matriz? (s/n): ").lower()
    if continuar != "s":
        print("Programa finalizado.")
        break
