# v2 - cálculo con validación

try:
    print("=== CALCULADORA DE CONSUMO ELÉCTRICO ===")

    potencia = float(input("Potencia (W): "))
    horas = float(input("Horas por día: "))
    dias = int(input("Días al mes: "))

    if potencia <= 0:
        print("Error: potencia inválida")
    else:
        consumo = (potencia * horas * dias) / 1000

        print(f"Consumo mensual: {consumo:.2f} kWh")

except:
    print("Error: entrada inválida")