# --- CAJA DEL KIOSCO ---

# 1. Pedir nombre del cliente
nombre = input("Cliente: ").strip()
while nombre.isalpha() == False:
    print("Error: El nombre solo puede tener letras.")
    nombre = input("Cliente: ").strip()

# 2. Pedir cuántos productos lleva
cant_txt = input("Cantidad de productos: ").strip()
# Valido que sea numero y que no sea cero
while cant_txt.isdigit() == False or int(cant_txt) == 0:
    print("Ingresá un número mayor a cero.")
    cant_txt = input("Cantidad de productos: ").strip()

cantidad = int(cant_txt)

# 3. Inicializar los totales en cero
total_sin = 0
total_con = 0

# 4. Cargar cada producto uno por uno
for i in range(1, cantidad + 1):
    print("--- Producto " + str(i) + " ---")
    
    # Pedir precio
    precio_txt = input("Precio: ").strip()
    while precio_txt.isdigit() == False:
        print("El precio tiene que ser un numero.")
        precio_txt = input("Precio: ").strip()
    
    precio = int(precio_txt)

    # Ver si tiene descuento
    desc = input("¿Tiene descuento? (S/N): ").strip().lower()
    while desc != "s" and desc != "n":
        print("Pone 's' o 'n'.")
        desc = input("¿Tiene descuento? (S/N): ").strip().lower()

    # Calcular el precio de este producto
    if desc == "s":
        # Le resto el 10 por ciento
        precio_final = precio * 0.90
        print("Se aplico descuento del 10%.")
    else:
        precio_final = precio
        print("No tiene descuento.")

    # Ir sumando a los totales
    total_sin = total_sin + precio
    total_con = total_con + precio_final

# 5. Calculos finales
ahorro = total_sin - total_con
promedio = total_con / cantidad

# 6. Mostrar todo por pantalla
print("RESUMEN DE COMPRA")
print("Cliente: " + nombre)
print("Total sin descuentos: $" + str(total_sin))
# Uso round para que no salgan mil decimales
print("Total a pagar: $" + str(round(total_con, 2)))
print("Ahorraste: $" + str(round(ahorro, 2)))
print("Promedio por producto: $" + str(round(promedio, 2)))