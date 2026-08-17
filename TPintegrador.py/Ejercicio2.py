#EJERCICIO 2
#1. Definir credenciales fijas en el código
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

#2. Permitir máximo 3 intentos para ingresar usuario y clave
while intentos < 3 and not acceso:
    usuario = input("Ingrese su usuario: ")
    clave = input("Ingrese su clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
    else:
        intentos += 1
        print(f"Credenciales incorrectas. Intento {intentos} de 3.")

if acceso:
    print("\n¡Bienvenido! Acceso concedido.\n")
    opcion = "0"  # un valor inicial para entrar al while

    #4. menú repetitivo 
    while opcion != "4":
        print("\n--- MENÚ ---")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje motivacional")
        print("4. Salir")
        
        opcion = input("Elija una opción: ")
        
        # Validación: numero entre 1 y 4 
        while not opcion.isdigit() or int(opcion) not in (1, 2, 3, 4):
            print("Opción inválida. Debe ingresar un número entre 1 y 4.")
            opcion = input("Elija una opción: ")

        #estado de inscripción
        if opcion == "1":
            print("Estado de inscripción: Inscrito")

        #cambio de clave
        elif opcion == "2":
            nueva_clave = input("Ingrese su nueva clave: ")
            confirmar_clave = input("Confirme su nueva clave: ")

            if len(nueva_clave) < 6:
                print("Error. La clave debe tener al menos 6 caracteres.")
            elif nueva_clave != confirmar_clave:
                print("Error. Las claves no coinciden.")
            else:
                clave_correcta = nueva_clave
                print("Clave cambiada exitosamente.")

        #mensaje motivacional
        elif opcion == "3":
            print("¡Sigue adelante! ¡No te rindas!")

        #salida
        elif opcion == "4": 
            print("Saliendo del programa. ¡Hasta luego!")

#3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
else:
    print("Cuenta bloqueada. Ha excedido el número máximo de intentos.")