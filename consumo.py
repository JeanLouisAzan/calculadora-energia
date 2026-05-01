# v1 - cálculo básico

potencia = float(input("Potencia (W): "))
horas = float(input("Horas por día: "))
dias = int(input("Días al mes: "))

consumo = (potencia * horas * dias) / 1000

print(f"Consumo mensual: {consumo} kWh")