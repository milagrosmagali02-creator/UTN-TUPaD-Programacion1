#EJERCICIO 3
# Turnos de Lunes (4 cupos)
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

# Turnos de Martes (3 cupos)
martes1 = ""
martes2 = ""
martes3 = ""

#1. Pedir nombre del operador (solo letras)
operador = input("Nombre del operador: ")
while not operador.isalpha():
    print("Nombre inválido. Solo se permiten letras.")
    operador = input("Nombre del operador: ")

opcion = "0"  # valor inicial que no sea "5", para entrar al while

#2. Mostrar menú 
while opcion != "5":
    print("\n--- MENÚ ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Elija una opción: ")

    # Validación: número entre 1 y 5
    while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5"):
        print("Opción inválida. Debe ingresar un número entre 1 y 5.")
        opcion = input("Elija una opción: ")

    #3. Reservar turno
    if opcion == "1":
        dia = input("Elija día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Día inválido. Ingrese 1 o 2.")
            dia = input("Elija día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            print("Nombre inválido. Solo se permiten letras.")
            paciente = input("Nombre del paciente: ")

        if dia == "1":  # Lunes
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: el paciente ya tiene turno reservado el lunes.")
            elif lunes1 == "":
                lunes1 = paciente
                print(f"Turno reservado para {paciente} el lunes en el primer cupo.")
            elif lunes2 == "":
                lunes2 = paciente
                print(f"Turno reservado para {paciente} el lunes en el segundo cupo.")
            elif lunes3 == "":
                lunes3 = paciente
                print(f"Turno reservado para {paciente} el lunes en el tercer cupo.")
            elif lunes4 == "":
                lunes4 = paciente
                print(f"Turno reservado para {paciente} el lunes en el cuarto cupo.")
            else:
                print("No hay más cupos disponibles para el lunes.")

        else:  # Martes
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: el paciente ya tiene turno reservado el martes.")
            elif martes1 == "":
                martes1 = paciente
                print(f"Turno reservado para {paciente} el martes en el primer cupo.")
            elif martes2 == "":
                martes2 = paciente
                print(f"Turno reservado para {paciente} el martes en el segundo cupo.")
            elif martes3 == "":
                martes3 = paciente
                print(f"Turno reservado para {paciente} el martes en el tercer cupo.")
            else:
                print("No hay más cupos disponibles para el martes.")

    #4. Cancelar turno
    elif opcion == "2":
        dia = input("Ingrese el dia (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Día inválido. Ingrese 1 o 2.")
            dia = input("Ingrese el dia (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha():
            print("Nombre inválido. Solo se permiten letras.")
            paciente = input("Nombre del paciente a cancelar: ")

        if dia == "1":  # Lunes
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                if paciente == lunes1:
                    lunes1 = ""
                elif paciente == lunes2:
                    lunes2 = ""
                elif paciente == lunes3:
                    lunes3 = ""
                elif paciente == lunes4:
                    lunes4 = ""
                print(f"Turno cancelado para {paciente} el lunes.")
            else:
                print(f"No hay turno reservado para {paciente} el lunes.")

        else:  # dia == "2", Martes
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                if paciente == martes1:
                    martes1 = ""
                elif paciente == martes2:
                    martes2 = ""
                elif paciente == martes3:
                    martes3 = ""
                print(f"Turno cancelado para {paciente} el martes.")
            else:
                print(f"No hay turno reservado para {paciente} el martes.")

    #5. Mostrar agenda
    elif opcion == "3":
        dia = input("Ingrese el día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Día inválido. Ingrese 1 o 2.")
            dia = input("Ingrese el día (1=Lunes, 2=Martes): ")

        if dia == "1":  # Lunes
            print("\n--- Agenda del Lunes ---")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")
            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")
            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")
            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")

        else:  # Martes
            print("\n--- Agenda del Martes ---")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")
            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")
            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    #6. Mostrar resumen general
    elif opcion == "4": 

        # Contar ocupados en Lunes
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1
        disponibles_lunes = 4 - ocupados_lunes

        # Contar ocupados en Martes
        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1
        disponibles_martes = 3 - ocupados_martes

        print("\n--- Resumen General ---")
        print(f"Lunes: {ocupados_lunes} ocupados, {disponibles_lunes} disponibles.")
        print(f"Martes: {ocupados_martes} ocupados, {disponibles_martes} disponibles.")

        # Día con más turnos ocupados
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos ocupados: Lunes.")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos ocupados: Martes.")
        else:
            print("Empate entre Lunes y Martes.")

    # Cerrar sistema
    elif opcion == "5":
       print("Cerrando sistema. ¡Hasta luego!") 