
# Gramatica del compilador

def es_letra(c):
    return c.isalpha()

def es_digito(c):
    return c.isdigit()

def analizador_lexico(codigo):
    i = 0
    tokens = []

    while i < len(codigo):
        c = codigo[i]

        if c.isspace():
            i += 1
            continue

        # Identificadores o palabras reservadas
        if es_letra(c):
            lexema = c
            i += 1
            while i < len(codigo) and (es_letra(codigo[i]) or es_digito(codigo[i])):
                lexema += codigo[i]
                i += 1

            tokens.append((lexema, 0))  # id = 0 en gramatica5
            continue

        # Operadores
        if c == '*':
            tokens.append(("*", 1))
        elif c == '+':
            tokens.append(("+", 2))
        elif c == '$':
            tokens.append(("$", 3))
        else:
            print("Símbolo no reconocido:", c)

        i += 1

    return tokens


# Cargar tabla .lr

def cargar_tabla_lr(nombre_archivo):
    with open(nombre_archivo, 'r') as f:
        num_reglas = int(f.readline())

        idRegla = []
        lonRegla = []
        nombreRegla = []

        for _ in range(num_reglas):
            linea = f.readline().split()
            idRegla.append(int(linea[0]))
            lonRegla.append(int(linea[1]))
            nombreRegla.append(linea[2])

        filas, columnas = map(int, f.readline().split())

        tabla = []
        for _ in range(filas):
            fila = list(map(int, f.readline().split()))
            tabla.append(fila)

    return num_reglas, idRegla, lonRegla, nombreRegla, tabla


# parser lr

def parser_lr(tokens, tabla, idRegla, lonRegla):
    pila = [0]
    i = 0

    print("\n--- INICIANDO ANÁLISIS LR ---\n")

    while True:
        estado = pila[-1]
        token = tokens[i][1]
        accion = tabla[estado][token]

        print("Pila:", pila, "| Token actual:", tokens[i], "| Acción:", accion)

        if accion > 0:
            # SHIFT
            pila.append(token)
            pila.append(accion)
            i += 1
        
        elif accion < 0:
            if accion == -1:
                print("\ CADENA ACEPTADA\n")
                return True

            regla = abs(accion) - 2
            print("Reduciendo con regla:", regla + 1)

            for _ in range(lonRegla[regla] * 2):
                pila.pop()

            estado = pila[-1]
            pila.append(idRegla[regla])
            pila.append(tabla[estado][idRegla[regla]])

        else:
            print("\n ERROR SINTÁCTICO\n")
            return False


# Menu principal

def Menu():
    while True:
        print("\n1. Analizar cadena")
        print("2. Salir")

        opcion = input("Opción: ")

        if opcion == '1':
            cadena = input("Ingrese la expresión (ej: a+b*c$): ")

            tokens = analizador_lexico(cadena)

            if tokens[-1][0] != '$':
                print("⚠ Agregando símbolo $ automáticamente")
                tokens.append(("$", 3))

            num_reglas, idRegla, lonRegla, nombreRegla, tabla = cargar_tabla_lr("gramatica5.lr")

            parser_lr(tokens, tabla, idRegla, lonRegla)

        elif opcion == '2':
            print("Hasta luego")
            break

        else:
            print("Opción inválida")

Menu()