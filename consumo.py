# v2 - cálculo con validación

try:

    print("=== VERSION FINAL PRO AL FINAL SOLO FUE PARA PROBAR EL CONFLICTO EN GITHUB BY ME")

    potencia = float(input("Potencia (W): "))
    horas = float(input("Horas por día: "))
    dias = int(input("Días al mes: "))

    if potencia <= 0:
        print("Error: potencia inválida")
    else:
        consumo = (potencia * horas * dias * 1.1) / 950

        print(f"Consumo mensual: {consumo:.2f} kWh")
        precio_kwh = float(input("Precio por kWh: "))
        costo = consumo * precio_kwh

        print(f"Costo mensual: S/ {costo:.2f}")
        
except:
    print("Error: entrada inválida")
