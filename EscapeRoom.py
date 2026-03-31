# --- VARIABLES ---
energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
racha = 0  # para que no force siempre la misma

# --- INGRESO ---
nombre = input("Ingresá tu nombre de agente: ").strip()
while nombre.isalpha() == False:
    print("Error: solo letras.")
    nombre = input("Ingresá tu nombre de agente: ").strip()

print("Bienvenido agente " + nombre + ". La boveda te espera.")

# --- JUEGO ---
while energia > 0 and tiempo > 0 and cerraduras < 3:

    # Bloqueo por alarma
    if alarma == True and tiempo <= 3:
        print("SISTEMA BLOQUEADO POR ALARMA. PERDISTE.")
        break

    print("****************************************")
    print("Agente: " + nombre)
    print("Energia: " + str(energia) + " | Tiempo: " + str(tiempo))
    print("Cerraduras: " + str(cerraduras) + "/3")
    
    if alarma == True:
        print("Alarma: PRENDIDA")
    else:
        print("Alarma: apagada")
    print("Codigo: " + codigo)
    print("****************************************")

    print("1) Forzar cerradura (-20 energia, -2 tiempo)")
    print("2) Hackear panel (-10 energia, -3 tiempo)")
    print("3) Descansar (+15 energia, -1 tiempo)")

    opcion = input("Que vas a hacer?: ").strip()
    while opcion != "1" and opcion != "2" and opcion != "3":
        print("Elegi 1, 2 o 3.")
        opcion = input("Que vas a hacer?: ").strip()

    # --- OPCION 1 ---
    if opcion == "1":
        energia = energia - 20
        tiempo = tiempo - 2
        racha = racha + 1

        if racha >= 3:
            print("Forzaste mucho y se trabo. SE ACTIVO LA ALARMA.")
            alarma = True
            racha = 0
        elif energia < 40:
            print("Tenés poca energia. Riesgo de alarma!")
            n = input("Elegi un numero (1, 2 o 3): ").strip()
            while n != "1" and n != "2" and n != "3":
                n = input("Elegi 1, 2 o 3: ").strip()
            
            if n == "3":
                print("Le erraste. Saltó la alarma.")
                alarma = True
            else:
                cerraduras = cerraduras + 1
                print("Bien! Abriste una cerradura.")
        else:
            cerraduras = cerraduras + 1
            print("Abriste una cerradura.")

    # --- OPCION 2 ---
    elif opcion == "2":
        racha = 0
        energia = energia - 10
        tiempo = tiempo - 3

        print("Hackeando...")
        for i in range(1, 5):
            codigo = codigo + "A"
            print("Cargando paso " + str(i))

        if len(codigo) >= 8:
            if cerraduras < 3:
                cerraduras = cerraduras + 1
                print("El codigo funciono! Una cerradura se abrio.")
                codigo = "" # lo limpio para que no sume de mas

    # --- OPCION 3 ---
    elif opcion == "3":
        racha = 0
        tiempo = tiempo - 1
        
        if alarma == True:
            energia = energia - 10
            print("No podes descansar bien con la alarma. Perdes 10 de energia.")
        else:
            energia = energia + 15
            if energia > 100:
                energia = 100
            print("Descansaste un poco.")

# --- RESULTADO FINAL ---
print("--- JUEGO TERMINADO ---")
if cerraduras == 3:
    print("GANASTE! Abriste la boveda.")
elif alarma == True and tiempo <= 3:
    print("PERDISTE. El sistema se bloqueo.")
elif energia <= 0:
    print("PERDISTE. Te quedaste sin fuerzas.")
else:
    print("PERDISTE. Se te acabo el tiempo.")

print("Estado final: " + str(cerraduras) + " cerraduras abiertas.")