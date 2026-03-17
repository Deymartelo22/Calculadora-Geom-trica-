# ============================================================
#   CALCULADORA GEOMÉTRICA - 9 FIGURAS
# ============================================================

pi = 3.1416  # Valor de PI

continuar = True
while continuar:

    # Menú principal
    print("====CALCULADORA GEOMETRICA====")
    print("¿Que figura deseas calcular?")
    print("1.triangulo")
    print("2.circulo")
    print("3.rectangulo")
    print("4.cuadrado")
    print("5.cubo") 
    print("6.esfera")
    print("7.cilindro")
    print("8.cono")
    print("9.triangulo rectangulo")
    print("0.salir")

    opcion = input("Elige una opcion: ")

    # Salir del programa
    if opcion == "0":
        continuar = False

    # ---- TRIANGULO ----
    # Área = (base × altura) / 2
    # Perímetro = lado1 + lado2 + lado3
    elif opcion == "1":
        dato_valido = False
        while not dato_valido:
            try:
                base = float(input("Base del triangulo: "))
                if base <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                altura = float(input("Altura del triangulo: "))
                if altura <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                lado1 = float(input("Lado 1: "))
                if lado1 <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                lado2 = float(input("Lado 2: "))
                if lado2 <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                lado3 = float(input("Lado 3: "))
                if lado3 <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = (base * altura) / 2        # A = (b × h) / 2
        perimetro = lado1 + lado2 + lado3 # P = l1 + l2 + l3
        print("==== TRIANGULO ====")
        print("Area:", area)
        print("Perimetro:", perimetro)
        input("\nPresiona ENTER para volver al menu...")

    # ---- CIRCULO ----
    # Área = π × r²
    # Perímetro = 2 × π × r
    elif opcion == "2":
        dato_valido = False
        while not dato_valido:
            try:
                radio = float(input("Radio del circulo: "))
                if radio <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = pi * radio ** 2
        perimetro = 2 * pi * radio
        print("==== CIRCULO ====")
        print("Area:", area)
        print("Perimetro:", perimetro)
        input("\nPresiona ENTER para volver al menu...")

    # ---- RECTANGULO ----
    # Área = base × altura
    # Perímetro = 2 × (base + altura)
    elif opcion == "3":
        dato_valido = False
        while not dato_valido:
            try:
                base = float(input("Base del rectangulo: "))
                if base <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                altura = float(input("Altura del rectangulo: "))
                if altura <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = base * altura
        perimetro = 2 * (base + altura)
        print("==== RECTANGULO ====")
        print("Area:", area)
        print("Perimetro:", perimetro)
        input("\nPresiona ENTER para volver al menu...")

    # ---- CUADRADO ----
    # Área = lado²
    # Perímetro = 4 × lado
    elif opcion == "4":
        dato_valido = False
        while not dato_valido:
            try:
                lado = float(input("Lado del cuadrado: "))
                if lado <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = lado ** 2
        perimetro = 4 * lado
        print("==== CUADRADO ====")
        print("Area:", area)
        print("Perimetro:", perimetro)
        input("\nPresiona ENTER para volver al menu...")

    # ---- CUBO ----
    # Área superficial = 6 × lado²
    # Volumen = lado³
    elif opcion == "5":
        dato_valido = False
        while not dato_valido:
            try:
                lado = float(input("Lado del cubo: "))
                if lado <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = 6 * lado ** 2
        volumen = lado ** 3
        print("==== CUBO ====")
        print("Area superficial:", area)
        print("Volumen:", volumen)
        input("\nPresiona ENTER para volver al menu...")

    # ---- ESFERA ----
    # Área superficial = 4 × π × r²
    # Volumen = (4/3) × π × r³
    elif opcion == "6":
        dato_valido = False
        while not dato_valido:
            try:
                radio = float(input("Radio de la esfera: "))
                if radio <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = 4 * pi * radio ** 2
        volumen = (4/3) * pi * radio ** 3
        print("==== ESFERA ====")
        print("Area superficial:", area)
        print("Volumen:", volumen)
        input("\nPresiona ENTER para volver al menu...")

    # ---- CILINDRO ----
    # Área superficial = 2πr² + 2πrh
    # Volumen = π × r² × h
    elif opcion == "7":
        dato_valido = False
        while not dato_valido:
            try:
                radio = float(input("Radio de la base: "))
                if radio <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                altura = float(input("Altura del cilindro: "))
                if altura <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        area = 2 * pi * radio ** 2 + 2 * pi * radio * altura
        volumen = pi * radio ** 2 * altura
        print("==== CILINDRO ====")
        print("Area superficial:", area)
        print("Volumen:", volumen)
        input("\nPresiona ENTER para volver al menu...")

    # ---- CONO ----
    # Generatriz = √(r² + h²)
    # Área superficial = πr² + πrl
    # Volumen = (1/3) × π × r² × h
    elif opcion == "8":
        dato_valido = False
        while not dato_valido:
            try:
                radio = float(input("Radio de la base: "))
                if radio <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                altura = float(input("Altura del cono: "))
                if altura <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        generatriz = (radio ** 2 + altura ** 2) ** 0.5
        area = pi * radio ** 2 + pi * radio * generatriz
        volumen = (1/3) * pi * radio ** 2 * altura
        print("==== CONO ====")
        print("Generatriz:", generatriz)
        print("Area superficial:", area)
        print("Volumen:", volumen)
        input("\nPresiona ENTER para volver al menu...")

    # ---- TRIANGULO RECTANGULO ----
    # Hipotenusa = √(cateto1² + cateto2²)  → Teorema de Pitágoras
    # Área = (cateto1 × cateto2) / 2
    # Perímetro = cateto1 + cateto2 + hipotenusa
    # Suma de ángulos = 90 + angulo1 + angulo2 = 180°
    elif opcion == "9":
        dato_valido = False
        while not dato_valido:
            try:
                cateto1 = float(input("Cateto 1: "))
                if cateto1 <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                cateto2 = float(input("Cateto 2: "))
                if cateto2 <= 0:
                    print("Error: debe ser mayor que cero")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        dato_valido = False
        while not dato_valido:
            try:
                angulo1 = float(input("Angulo agudo (entre 0 y 90): "))
                if angulo1 <= 0 or angulo1 >= 90:
                    print("Error: debe ser entre 0 y 90")
                else:
                    dato_valido = True
            except:
                print("Error: escribe solo números")

        hipotenusa = (cateto1 ** 2 + cateto2 ** 2) ** 0.5
        area = (cateto1 * cateto2) / 2
        perimetro = cateto1 + cateto2 + hipotenusa
        angulo2 = 90 - angulo1
        print("==== TRIANGULO RECTANGULO ====")
        print("Hipotenusa:", hipotenusa)
        print("Area:", area)
        print("Perimetro:", perimetro)
        print("Angulo recto: 90°")
        print("Angulo 1:", angulo1, "°")
        print("Angulo 2:", angulo2, "°")
        print("Suma de angulos: 180°")
        input("\nPresiona ENTER para volver al menu...")

    # Opción no válida
    else:
        print("Opción inválida, intenta de nuevo")