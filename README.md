_________________________________Introducción_________________________________

En esta práctica se desarrolló un analizador sintáctico utilizando el método LR(1), el cual permite reconocer cadenas pertenecientes 
a una gramática libre de contexto mediante el uso de una tabla de análisis sintáctico.

El sistema implementado integra dos componentes principales:

    -Analizador Léxico
    -Analizador Sintáctico LR(1)

El analizador léxico se encarga de transformar la cadena de entrada en una secuencia de tokens, mientras que el analizador sintáctico 
verifica si dicha secuencia cumple con las reglas definidas en la gramática.


_________________________________Objetivo_________________________________

Implementar un parser LR(1) que:

    -Lea una tabla LR desde un archivo .lr
    -Utilice los tokens generados por el analizador léxico
    -Ejecute el algoritmo Shift-Reduce
    -Determine si una cadena es aceptada o rechazada


_________________________________Marco Teórico_________________________________

El análisis sintáctico LR pertenece a la familia de analizadores bottom-up (de abajo hacia arriba).
LR significa:
    
    L: lectura de izquierda a derecha
    R: construcción de la derivación más a la derecha en reversa

El método utiliza:

    Una pila
    Una tabla LR
    Acciones Shift, Reduce, Accept y Error


_________________________________Estructura del Archivo .lr_________________________________

El archivo .lr contiene:

    Número total de reglas
    Vector idRegla (no terminal izquierdo)
    Vector lonRegla (longitud del lado derecho)
    Dimensiones de la tabla
    Tabla LR codificada en enteros

Los valores de la tabla significan:

    Positivo → Shift
    Negativo → Reduce
    -1 → Accept
    0 → Error

_________________________________Ejemplo de Ejecución_________________________________

Entrada:

    a+b*c$

Proceso:

    Shift
    Reduce
    Shift
    Reduce
    Accept

Resultado final:

    Cadena aceptada correctamente.

_________________________________Conclusión_________________________________

La implementación del analizador sintáctico LR(1) permitió comprender el funcionamiento interno del algoritmo Shift-Reduce y la importancia de la tabla LR en la toma de decisiones.
Se logró integrar correctamente el analizador léxico con el sintáctico, logrando aceptar cadenas válidas de acuerdo con la gramática definida.
