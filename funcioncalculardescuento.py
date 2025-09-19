def calcular_descuento(monto_total, porcentaje_descuento=15):
    """
    Calcula el descuento aplicado al monto total de la compra.

    Parámetros:
        monto_total (float): El total de la compra.
        porcentaje_descuento (float): El porcentaje de descuento (por defecto 15%).

    Retorna:
        float: El monto del descuento calculado.
    """
    descuento = monto_total * (porcentaje_descuento / 100)
    return descuento


# Programa principal
# Primera llamada: solo monto (usa 15% por defecto)
monto1 = 200
descuento1 = calcular_descuento(monto1)
total1 = monto1 - descuento1

# Segunda llamada: monto + porcentaje (por ejemplo, 20%)
monto2 = 350
descuento2 = calcular_descuento(monto2, 20)
total2 = monto2 - descuento2

# Mostrar resultados
print("---- Resultados ----")
print(f"Monto de la compra: ${monto1}")
print(f"Descuento aplicado (15%): ${descuento1}")
print(f"Monto final a pagar: ${total1}\n")

print(f"Monto de la compra: ${monto2}")
print(f"Descuento aplicado (20%): ${descuento2}")
print(f"Monto final a pagar: ${total2}")
