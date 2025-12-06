while True:
    ingreso_mensual = float(input("Ingrese su ingreso mensual: "))

    ingreso_anual = ingreso_mensual * 14

    print("\nIngreso anual:", ingreso_anual)

    impuesto_total = 0
    impuestos_tramos = []

    limite1 = 20000
    if ingreso_anual > 0:
        monto_tramo = min(ingreso_anual, limite1) - 0
        impuesto = monto_tramo * 0.00
        impuestos_tramos.append(("0 - 20000", impuesto))
        impuesto_total += impuesto

    limite2 = 50000
    if ingreso_anual > limite1:
        monto_tramo = min(ingreso_anual, limite2) - limite1
        impuesto = monto_tramo * 0.10
        impuestos_tramos.append(("20000 - 50000", impuesto))
        impuesto_total += impuesto

    limite3 = 100000
    if ingreso_anual > limite2:
        monto_tramo = min(ingreso_anual, limite3) - limite2
        impuesto = monto_tramo * 0.20
        impuestos_tramos.append(("50000 - 100000", impuesto))
        impuesto_total += impuesto

    if ingreso_anual > limite3:
        monto_tramo = ingreso_anual - limite3
        impuesto = monto_tramo * 0.30
        impuestos_tramos.append(("Más de 100000", impuesto))
        impuesto_total += impuesto

    print("\nImpuesto por tramo:")
    for tramo, imp in impuestos_tramos:
        print(f"{tramo}: S/. {imp}")

    print("\nTotal de impuestos:", impuesto_total)

    tasa_efectiva = (impuesto_total / ingreso_anual) * 100
    print("Tasa efectiva real:", tasa_efectiva, "%")

    continuar = input("\n¿Desea ingresar otro sueldo? (s/n): ").lower()

    if continuar != "s":
        print("Programa finalizado.")
        break
