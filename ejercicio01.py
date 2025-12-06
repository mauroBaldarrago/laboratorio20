salario_base = float(input("Ingrese el salario base: "))
horas_extras = float(input("Ingrese las horas extras trabajadas: "))
pago_hora_extra = float(input("Ingrese el pago por hora extra: "))
bono = float(input("Ingrese el bono adicional: "))
afp = float(input("Ingrese el porcentaje de AFP (%): "))
salud = float(input("Ingrese el porcentaje de salud (%): "))

salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono

descuento_afp = salario_base * (afp / 100)
descuento_salud = salario_base * (salud / 100)
descuentos_totales = descuento_afp + descuento_salud

salario_neto = salario_bruto - descuentos_totales

print("\n")
print("Salario bruto: S/.", salario_bruto)
print("Descuentos totales: S/.", descuentos_totales)
print("Salario neto: S/.", salario_neto)