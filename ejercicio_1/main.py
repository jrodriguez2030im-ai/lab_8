"""
Mapa de puestos

DATOS
puestos = [[1, 0, 1], [0, 0, 1]]
0: disponible. 1: ocupado. Las coordenadas son tuplas (fila, columna), desde cero.

IMPLEMENTA
1. crear_mapa(puestos): devuelve un diccionario {(fila, columna): estado}.
   Utiliza una comprension de diccionarios.
2. obtener_disponibles(puestos): devuelve un set de coordenadas disponibles.
   Utiliza una comprension de conjuntos.
No modifiques el tablero.

COMPROBACIONES CON PRINT
- Muestra el mapa completo y los disponibles.
- Consulta el estado de (1, 2) en el mapa: debe ser 1.
- Disponibles esperados: {(0, 1), (1, 0), (1, 1)}. El orden no importa.
- Agrega y comprueba otro tablero propio.

ANALISIS EN COMENTARIOS
- Cuantas celdas se revisan al obtener los disponibles en el ejemplo?
- Cuantas se revisan para f filas y c columnas? Y para n filas y n columnas?

COMMIT SUGERIDO
Completa ejercicio 1: mapa y puestos disponibles
"""

def crear_mapa(puestos):
    #Comprension de diccionarios
    """
        puestos: Es una variable con estructura lista de listas
        En este caso, se puede analizar de dos formas
        
        A partir de la posicion de los elementos en la lista de listas
        A partir de la posicion de los elementos y los elementos en listas de listas
        
        
        En clases anteriores, hemos usado dos formas del ciclo for. Por ejemplo:
        
        posiciones      0        1        2
        productos = ["mango", "pera", "manzana"]
        len(productos) -> Retorna 3 en este ejemplo
        
        
        for i in range(len(productos)): Para obtener los indices de las posiciones de la lista
                                        En este ejemplo i toma los valores 0, 1 y 2
        
        for producto in productos:      Para obtener los elementos de la lista
                                        En este ejemplo producto toma los valores "mango", "pera" y "manzana"
                                        
        Hay una nueva forma, que funciona con enumerate
        for i, producto in enumerate(productos):    Para obtener tanto los indices de las posiciones de la lista, 
                                                    como los elementos de la misma.
                                                    En este ejemplo tenemos
                                                    
                                        Iteracion | Valor i | Valor producto
                                            1          0         "mango"
                                            2          1         "pera"
                                            3          2         "manzana"

    """
    #Comprensi0n de diccionarios a partir de las posiciones en la lista de listas puestos
    # i posicion de la fila
    # j posicion en la columna
    # puestos[i][j]: Elemento en la fila i, columna j
    #                         Expresion   |          Recorrido de lista de listas      
    mapa_posicion = {(i, j): puestos[i][j] for i in range(len(puestos)) for j in range(len(puestos[i]))}    
    
    
    #Comprension de diccionarios a partir de las posiciones en la lista de listas puestos
    #                            Expresion   |          Recorrido de lista de listas        
    mapa_enumerate = {(fila, columna): estado for fila, fila_elemento in enumerate(puestos) for columna, estado in enumerate(fila_elemento)}
    
    #Ambos retornan la misma forma, lo que cambia es el planteamiento de comprensión de diccionarios
    #print(f"Mapa posicion {mapa_posicion} - Mapa enumerate {mapa_enumerate}") 
    
    return mapa_posicion


def obtener_disponibles(puestos):
    """
    Enunciado pide
    
    obtener_disponibles(puestos): devuelve un set de coordenadas disponibles.
                                    Utiliza una comprension de conjuntos.
    """
    
    
    # Estructura de comprension
    #             Expresion     |          Recorrido de lista de listas                               |      Condición                                         
    resultado = {(fila, columna) for fila in range(len(puestos)) for columna in range(len(puestos[0])) if puestos[fila][columna] == 0}
    
    return resultado


if __name__ == "__main__":
    puestos = [[1, 0, 1], [0, 0, 1]]

    # TODO: escribe las llamadas y muestra los resultados con print.
    
    
    # TODO: agrega al menos un caso propio.
    
    # Muestra el mapa completo y los disponibles.
    mapa = crear_mapa(puestos)
    puestos_disponibles = obtener_disponibles(puestos)
    
    print(f"Mapa disponible: {mapa} \nPuestos disponibles: {puestos_disponibles}")
    
    #Consulta el estado de (1, 2) en el mapa: debe ser 1.
    coordenada = (1,2)
    print(f"Estado de coordenada {coordenada}: {mapa[coordenada]}")
    
    #Agrega y comprueba otro tablero propio.
    nuevos_puestos = [[1, 1, 0, 1], [1, 0, 0, 0], [1, 0, 0, 1], [1, 0, 0, 0]]
    
    mapa = crear_mapa(nuevos_puestos)
    puestos_disponibles = obtener_disponibles(nuevos_puestos)
        
    print(f"Nuevo mapa disponible: {mapa} \nPuestos disponibles: {puestos_disponibles}")
        
    #Consulta el estado de (1, 2) en el mapa: debe ser 1.
    coordenada = (3,2)
    print(f"Estado de coordenada {coordenada}: {mapa[coordenada]}")
    
    
    

# ANALISIS
# TODO: responde aqui las preguntas del enunciado.  



def crear_mapa(puestos):
    # Comprension de diccionarios {(fila, columna): estado}
    return {
        (fila, columna): estado
        for fila, fila_elemento in enumerate(puestos)
        for columna, estado in enumerate(fila_elemento)
    }


def obtener_disponibles(puestos):
    # Comprension de conjuntos con las coordenadas cuyo estado es 0 (disponible)
    # Se usa len(puestos[fila]) por si alguna fila tuviera distinta longitud
    return {
        (fila, columna)
        for fila in range(len(puestos))
        for columna in range(len(puestos[fila]))
        if puestos[fila][columna] == 0
    }


if __name__ == "__main__":
    puestos = [[1, 0, 1], [0, 0, 1]]

    # 1. Muestra el mapa completo y los disponibles.
    mapa = crear_mapa(puestos)
    puestos_disponibles = obtener_disponibles(puestos)

    print("=== CASO DEL ENUNCIADO ===")
    print(f"Mapa completo: {mapa}")
    print(f"Puestos disponibles: {puestos_disponibles}")

    # 2. Consulta el estado de (1, 2) en el mapa: debe ser 1.
    coordenada = (1, 2)
    print(f"Estado de coordenada {coordenada}: {mapa[coordenada]}")

    # 3. Agrega y comprueba otro tablero propio.
    nuevos_puestos = [
        [1, 1, 0, 1],
        [1, 0, 0, 0],
        [1, 0, 0, 1],
        [1, 0, 0, 0]
    ]

    nuevo_mapa = crear_mapa(nuevos_puestos)
    nuevos_disponibles = obtener_disponibles(nuevos_puestos)

    print("\n=== CASO PROPIO ===")
    print(f"Nuevo mapa completo: {nuevo_mapa}")
    print(f"Nuevos puestos disponibles: {nuevos_disponibles}")

    coordenada_propia = (3, 2)
    print(f"Estado de coordenada {coordenada_propia}: {nuevo_mapa[coordenada_propia]}")


# ANALISIS
# 1. Cuantas celdas se revisan al obtener los disponibles en el ejemplo?
#    En puestos = [[1, 0, 1], [0, 0, 1]] hay 2 filas y 3 columnas.
#    Se revisan 2 * 3 = 6 celdas en total (todas se evaluan para comprobar si son 0).
#
# 2. Cuantas se revisan para f filas y c columnas? Y para n filas y n columnas?
#    - Para f filas y c columnas: se revisan f * c celdas (complejidad O(f * c)).
#    - Para n filas y n columnas: se revisan n * n = n^2 celdas (complejidad O(n^2)).