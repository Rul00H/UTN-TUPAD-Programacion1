# --- CONFIGURACION ---
print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ").strip()
while nombre.isalpha() == False:
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ").strip()

# Variables del juego
hp_jugador = 100
hp_enemigo = 100
pociones = 3
ataque_pesado = 15
ataque_enemigo = 12
mi_turno = True 

print("\n=== INICIO DEL COMBATE ===")

# --- BUCLE DE PELEA ---
while hp_jugador > 0 and hp_enemigo > 0:

    print("" + nombre + " HP: " + str(hp_jugador) + " | Enemigo HP: " + str(hp_enemigo))
    print("Pociones: " + str(pociones))

    if mi_turno == True:
        print("Elige accion:")
        print("1. Ataque Pesado")
        print("2. Rafaga Veloz")
        print("3. Curar")

        opcion = input("Opcion: ").strip()
        while opcion.isdigit() == False or (opcion != "1" and opcion != "2" and opcion != "3"):
            print("Error: Ingrese 1, 2 o 3.")
            opcion = input("Opcion: ").strip()

        if opcion == "1":
            # Si el enemigo tiene poca vida meto critico
            if hp_enemigo < 20:
                danio = ataque_pesado * 1.5 # float
                print("¡GOLPE CRITICO!")
            else:
                danio = ataque_pesado
            
            hp_enemigo = hp_enemigo - danio
            print("Le sacaste " + str(danio) + " de vida al enemigo")

        elif opcion == "2":
            print(">> ¡Rafaga de golpes!")
            for i in range(3):
                hp_enemigo = hp_enemigo - 5
                print("  > Golpe de 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                hp_jugador = hp_jugador + 30
                if hp_jugador > 100:
                    hp_jugador = 100
                pociones = pociones - 1
                print("Te curaste. Ahora tenes " + str(hp_jugador) + " HP")
            else:
                print("No tenes pociones, perdiste el turno buscando.")

        mi_turno = False # Le toca al otro

    else:
        # Turno del enemigo
        if hp_enemigo > 0:
            hp_jugador = hp_jugador - ataque_enemigo
            print(">> El enemigo te pego por " + str(ataque_enemigo))
        
        mi_turno = True
        print("=== SIGUIENTE TURNO ===")

# --- RESULTADOS ---
print("******************************")
if hp_jugador > 0:
    print("GANASTE! " + nombre + " gano la batalla.")
else:
    print("PERDISTE. Moriste en la arena.")
print("******************************")