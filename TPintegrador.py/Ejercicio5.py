#EJERCICIO 5

#2. Inicialización de Estadísticas
vida_jugador = 100        # int
vida_enemigo = 100        # int
pociones = 3               # int
daño_pesado = 15           # int
daño_enemigo = 12          # int
turno_jugador = True       # boolean

#1. Configuración del personaje 
print("--- BIENVENIDO A LA ARENA ---")
nombre_jugador = input("Ingresa tu nombre: ")  # string
while not nombre_jugador.isalpha():     #validamos con .isalpha
    print("Error. Solo se permiten letras.")
    nombre_jugador = input("Ingresa tu nombre: ")  # string


#3. Ciclo de combate
print("\n=== INICIO DEL COMBATE ===")
while vida_jugador > 0 and vida_enemigo > 0:

    # Mostrar estado actual
    print(f"\n{nombre_jugador}: {vida_jugador} HP | Enemigo: {vida_enemigo} HP | Pociones: {pociones}")

    #menu de acciones    
    print("\nTurno del jugador:")
    print("1. Ataque pesado.")
    print("2. Ráfaga veloz.")
    print("3. Curar.")

    accion = input("Elige tu acción (1/2/3): ")
    while not accion.isdigit() or (accion!= "1" and accion != "2" and accion != "3"):  #validamos que sea un número y que sea 1, 2 o 3
        print("Error. Solo se permiten los números 1, 2 o 3.")
        accion = input("Elige tu acción (1/2/3): ")

    #Acción A
    if accion == "1":
        if vida_enemigo < 20:
            daño_final = daño_pesado * 1.5  # golpe crítico, resultado float
            print("> ¡GOLPE CRÍTICO!")
        else:
            daño_final = daño_pesado
        
        vida_enemigo -= daño_final
        print(f"¡Atacaste al enemigo por {daño_final} puntos de daño!")

    #Acción B
    elif accion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")


    #Acción C 
    elif accion == "3":
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("¡Te has curado!")
        else:
            print("¡No te quedan pociones!")

    # Turno del enemigo 
    print(f">> ¡El enemigo te atacó por {daño_enemigo} puntos de daño!")
    vida_jugador -= daño_enemigo

# Fin del juego
print("\n=== FIN DEL COMBATE ===")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")