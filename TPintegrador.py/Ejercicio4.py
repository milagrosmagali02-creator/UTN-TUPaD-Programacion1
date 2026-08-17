#EJERCICIO 4
# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

#variable para la regla anti-spam
forzados_seguidos = 0

#variable para saber si el juego termino bloqueado por alarma
bloqueado = False

print("--- BIENVENIDO A LA BÓVEDA ---")
agente = input("Nombre del agente: ")  #pedimos nombre del agente
while not agente.isalpha():            #validamos con .isalpha
    print("Error: Solo se permiten letras.")
    agente = input("Nombre del agente: ")

print("\n=== INICIO DEL ESCAPE ROOM ===")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:

    # Mostrar estado actual
    print(f"\nAgente: {agente}, Energía: {energia}, Tiempo: {tiempo}, Cerraduras abiertas: {cerraduras_abiertas}/3")

    #menu de acciones
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    accion = input("Elige una acción (1, 2 o 3): ")
    while not accion.isdigit() or (accion != "1" and accion != "2" and accion != "3"):
        print("Error: Debes elegir una opción válida (1, 2 o 3).")
        accion = input("Elige una acción (1, 2 o 3): ")

    #1. Forzar cerradura
    if accion == "1":                         
        forzados_seguidos += 1

        #regla anti-spam
        if forzados_seguidos == 3:
            energia -= 20
            tiempo -= 2
            alarma = True
            print("\n¡ALERTA! Has forzado la cerradura 3 veces seguidas. Se ha activado la alarma.")

        else:
            energia -= 20
            tiempo -= 2

            #energia debajo de los 40, riesgo de alarma
            if energia < 40:
                print("\n¡CUIDADO! Tu energía está por debajo de 40. Hay riesgo de activar la alarma.")
                riesgo = input("Elige un numero (1,2 o 3): ")
                while not riesgo.isdigit() or (riesgo != "1" and riesgo != "2" and riesgo != "3"):
                    print("Error: Debes elegir un número válido (1, 2 o 3).")
                    riesgo = input("Elige un numero (1,2 o 3): ")

                #alarma activada
                if riesgo == "3":
                    alarma = True
                    print("\n¡ALERTA! Se ha activado la alarma.")

            #abre una cerradura, no hay alarma 
            if not alarma:
                cerraduras_abiertas += 1
                print(f"\n¡ÉXITO! Has abierto una cerradura. Cerraduras abiertas: {cerraduras_abiertas}/3")

    #2. hackear panel
    elif accion == "2":
        forzados_seguidos = 0  #se corta la racha de "forzar seguidas"
        
        energia -= 10
        tiempo -= 3
        
        print("\n>> Iniciando hackeo del panel...")
        for i in range(4):
            codigo_parcial += "A"
            print(f"> Progreso: {codigo_parcial}")
        
        # Si llega a 8 caracteres o más, se abre 1 cerradura automáticamente
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print(f"¡Código completo! Cerradura abierta automáticamente. Cerraduras abiertas: {cerraduras_abiertas}/3")

    #3. descansar
    elif accion == "3":
        forzados_seguidos = 0  # se corta la racha de "forzar seguidas"

        energia += 15
        tiempo -= 1

        if alarma:
            energia -= 10
            print("\n¡ALERTA! La alarma está activada. Descansar te cuesta más energía.")

        # Limitar la energía máxima a 100
        if energia > 100:
            energia = 100   

        print("\n>> Descansando... Recuperas algo de energía.")

    #regla de bloqueo por alarma
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True
        print("\n¡ALERTA! La alarma sigue activada y el tiempo está por acabarse. Has sido bloqueado.")

print("\n=== FIN DEL JUEGO ===")

if cerraduras_abiertas == 3:
    print(f"¡FELICIDADES, {agente}! Has abierto todas las cerraduras y escapado con éxito.")
elif bloqueado:
    print(f"¡LO SIENTO, {agente}! Has sido bloqueado por la alarma. No lograste escapar.")
else:
    print(f"¡LO SIENTO, {agente}! No lograste abrir todas las cerraduras a tiempo. Energía: {energia}, Tiempo: {tiempo}.")