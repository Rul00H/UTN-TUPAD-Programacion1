
# SISTEMA DE ACCESO AL CAMPUS

usuario_correcto = "alumno"
clave_correcta = "python123"
clave_actual = "python123"

intentos = 0
acceso = False

# LOGIN - máximo 3 intentos

while intentos < 3:
    intentos = intentos + 1
    print("Intento " + str(intentos) + "/3")

    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
        intentos = 3  # forzamos que el while no siga

    else:
        print("Error: credenciales inválidas.")

if acceso == False:
    print("Cuenta bloqueada.")

# MENÚ PRINCIPAL

if acceso == True:

    opcion = ""

    while opcion != "4":

        print("")
        print("1) Estado   2) Cambiar clave   3) Mensaje   4) Salir")
        opcion = input("Opción: ")

        # --- Validación: que sea número ---
        if opcion.isdigit() == False:
            print("Error: ingrese un número válido.")

        # --- Validación: que esté entre 1 y 4 ---
        elif opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4":
            print("Error: opción fuera de rango.")

        # --- Opción 1: estado ---
        elif opcion == "1":
            print("Estado: Inscripto")

        # --- Opción 2: cambiar clave ---
        elif opcion == "2":
            nueva_clave = input("Nueva clave: ")

            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")

            else:
                confirmacion = input("Confirmá la clave: ")

                if nueva_clave == confirmacion:
                    clave_actual = nueva_clave
                    print("Clave actualizada correctamente.")
                else:
                    print("Error: las claves no coinciden.")

        # --- Opción 3: mensaje motivacional ---
        elif opcion == "3":
            print("El esfuerzo de hoy es el éxito de mañana.")

        # --- Opción 4: salir ---
        elif opcion == "4":
            print("Sesión cerrada. ¡Hasta pronto!")
