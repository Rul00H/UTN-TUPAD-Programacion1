# SISTEMA DE TURNOS MEDICOS 

# 1. Variables de los turnos (vacios al principio)
l1 = ""
l2 = ""
l3 = ""
l4 = ""
m1 = ""
m2 = ""
m3 = ""

# 2. Nombre del que usa el programa
operador = input("Ingresá tu nombre (operador): ").strip()
while operador.isalpha() == False:
    print("Error: El nombre solo debe tener letras.")
    operador = input("Ingresá tu nombre: ").strip()

print("¡Bienvenido/a, " + operador + "!")

# 3. Menu principal
op = ""
while op != "5":
    print("----------------------------------------")
    print("  MENU PRINCIPAL | Operador: " + operador)
    print("----------------------------------------")
    print("  1) Reservar turno")
    print("  2) Cancelar turno")
    print("  3) Ver agenda del dia")
    print("  4) Ver resumen general")
    print("  5) Cerrar sistema")
    print("----------------------------------------")

    op = input("Elegi una opcion (1-5): ").strip()

    # Logica para opciones 1, 2 y 3 (piden dia)
    if op == "1" or op == "2" or op == "3":
        dia = input("Elegi dia (1=Lunes / 2=Martes): ").strip()
        while dia != "1" and dia != "2":
            dia = input("Opcion invalida. Ingresa 1 o 2: ").strip()

        # RESERVAR
        if op == "1":
            paciente = input("Nombre del paciente: ").strip()
            while paciente.isalpha() == False:
                paciente = input("Error: Usa solo letras: ").strip()

            if dia == "1":
                # Checkeo si ya esta anotado
                if paciente == l1 or paciente == l2 or paciente == l3 or paciente == l4:
                    print("ALERTA: " + paciente + " ya tiene un turno el Lunes.")
                elif l1 == "":
                    l1 = paciente
                    print("Asignado: Lunes - Turno 1")
                elif l2 == "":
                    l2 = paciente
                    print("Asignado: Lunes - Turno 2")
                elif l3 == "":
                    l3 = paciente
                    print("Asignado: Lunes - Turno 3")
                elif l4 == "":
                    l4 = paciente
                    print("Asignado: Lunes - Turno 4")
                else:
                    print("No hay mas cupos el Lunes.")
            else: 
                # Turnos del Martes
                if paciente == m1 or paciente == m2 or paciente == m3:
                    print("ALERTA: " + paciente + " ya tiene un turno el Martes.")
                elif m1 == "":
                    m1 = paciente
                    print("Asignado: Martes - Turno 1")
                elif m2 == "":
                    m2 = paciente
                    print("Asignado: Martes - Turno 2")
                elif m3 == "":
                    m3 = paciente
                    print("Asignado: Martes - Turno 3")
                else:
                    print("No hay mas cupos el Martes.")

        # CANCELAR
        elif op == "2":
            p_borrar = input("Nombre del paciente a cancelar: ").strip()
            listo = False
            
            if dia == "1":
                if l1 == p_borrar: l1 = ""; listo = True
                elif l2 == p_borrar: l2 = ""; listo = True
                elif l3 == p_borrar: l3 = ""; listo = True
                elif l4 == p_borrar: l4 = ""; listo = True
            else:
                if m1 == p_borrar: m1 = ""; listo = True
                elif m2 == p_borrar: m2 = ""; listo = True
                elif m3 == p_borrar: m3 = ""; listo = True
            
            if listo == True:
                print("Turno de " + p_borrar + " cancelado.")
            else:
                print("No se encontro a " + p_borrar + " ese dia.")

        # VER AGENDA
        elif op == "3":
            if dia == "1":
                print("--- Agenda Lunes ---")
                print("Turno 1: " + l1)
                print("Turno 2: " + l2)
                print("Turno 3: " + l3)
                print("Turno 4: " + l4)
            else:
                print("--- Agenda Martes ---")
                print("Turno 1: " + m1)
                print("Turno 2: " + m2)
                print("Turno 3: " + m3)

    # RESUMEN GENERAL
    elif op == "4":
        # Sumo 1 por cada turno que no este vacio
        c_lunes = 0
        if l1 != "": c_lunes = c_lunes + 1
        if l2 != "": c_lunes = c_lunes + 1
        if l3 != "": c_lunes = c_lunes + 1
        if l4 != "": c_lunes = c_lunes + 1
        
        c_martes = 0
        if m1 != "": c_martes = c_martes + 1
        if m2 != "": c_martes = c_martes + 1
        if m3 != "": c_martes = c_martes + 1

        print("\n--- RESUMEN ---")
        print("Lunes: " + str(c_lunes) + " ocupados.")
        print("Martes: " + str(c_martes) + " ocupados.")

        if c_lunes > c_martes:
            print("El Lunes tiene mas gente.")
        elif c_martes > c_lunes:
            print("El Martes tiene mas gente.")
        else:
            print("Los dos dias tienen la misma cantidad.")

    elif op == "5":
        print("Cerrando... Chau " + operador)
    
    else:
        print("Opcion incorrecta.")