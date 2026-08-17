#EJERCICIO 1

total_s_descuento = 0
total_c_descuento = 0

# 1. Pedir nombre del cliente, validar con .isalpha()
nombre = input("Cliente: ")
while not nombre.isalpha():
    print("Nombre inválido. Solo se permiten letras y no puede estar vacío.")
    nombre = input("Cliente: ")

# 2. Pedir cantidad de productos a comprar, validar con .isdigit()
cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Cantidad inválida. Debe ser un número entero positivo.")
    cantidad = input("Cantidad de productos: ")
cantidad = int(cantidad)

#3. Ciclo para cada producto
for i in range(cantidad):

    # Pedir precio (entero, validar .isdigit()).
    precio = input(f"Precio del producto {i+1}: ")
    while not precio.isdigit() or int(precio) <= 0:
        print("Precio inválido. Debe ser un número entero positivo.")
        precio = input(f"Precio del producto {i+1}: ")
    precio = int(precio)

    # si tiene descuento pedir S/N 
    descuento = input("¿Tiene descuento? (S/N): ").lower() #Validamos con .lower() para que acepte mayúsculas y minúsculas
    while descuento not in ('s', 'n'):
        print("Entrada inválida. Por favor ingrese 'S' para sí o 'N' para no.")
        descuento = input("¿Tiene descuento? (S/N): ").lower()

    # Acumular total sin descuentos
    total_s_descuento += precio

    # Aplicar 10% de descuento si corresponde
    if descuento == 's':
        precio_c_descuento = precio * 0.9
        total_c_descuento += precio_c_descuento
    else:
        total_c_descuento += precio

# 4. Al final mostrar
ahorro = total_s_descuento - total_c_descuento
promedio = total_c_descuento / cantidad

print(f"\nTotal sin descuentos: ${total_s_descuento}")
print(f"Total con descuentos: ${total_c_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")