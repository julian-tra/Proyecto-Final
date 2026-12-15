import random


def crear_tableros(tamano, minas):
    """Genera la matriz oculta (minas) y la matriz visible para el jugador."""
    matriz_oculta = [["■" for _ in range(tamano)] for _ in range(tamano)]
    matriz_visible = [["#" for _ in range(tamano)] for _ in range(tamano)]

    posiciones = random.sample(range(tamano * tamano), minas)
    for pos in posiciones:
        fila = pos // tamano
        columna = pos % tamano
        matriz_oculta[fila][columna] = "○"

    return matriz_oculta, matriz_visible


def contar_minas_cercanas(matriz_oculta, fila, columna):
    """Cuenta cuántas minas hay en las 8 casillas adyacentes."""
    tamano = len(matriz_oculta)
    total = 0
    for f in range(max(0, fila - 1), min(tamano, fila + 2)):
        for c in range(max(0, columna - 1), min(tamano, columna + 2)):
            if matriz_oculta[f][c] == "○":
                total += 1
    return total


def asegurar_primera_jugada(matriz_oculta, fila, columna):
    """
    Asegura que la primera casilla descubierta tenga 0 minas alrededor,
    garantizando un despeje recursivo en cascada desde el primer turno.
    """
    if (
        contar_minas_cercanas(matriz_oculta, fila, columna) == 0
        and matriz_oculta[fila][columna] != "○"
    ):
        return

    tamano = len(matriz_oculta)
    minas_actuales = [
        (i, j)
        for i in range(tamano)
        for j in range(tamano)
        if matriz_oculta[i][j] == "○"
    ]

    zona_prohibida = {
        (f, c)
        for f in range(max(0, fila - 1), min(tamano, fila + 2))
        for c in range(max(0, columna - 1), min(tamano, columna + 2))
    }
    candidatos = [
        (i, j)
        for i in range(tamano)
        for j in range(tamano)
        if (i, j) not in zona_prohibida
    ]

    # Respaldo si no caben todas las minas fuera de la zona 3x3
    if len(candidatos) < len(minas_actuales):
        candidatos = [
            (i, j)
            for i in range(tamano)
            for j in range(tamano)
            if (i, j) != (fila, columna)
        ]

    for i, j in minas_actuales:
        matriz_oculta[i][j] = "■"

    for nueva_f, nueva_c in random.sample(candidatos, len(minas_actuales)):
        matriz_oculta[nueva_f][nueva_c] = "○"


def descubrir_recursivo(matriz_oculta, matriz_visible, fila, columna):
    """
    FUNCIÓN RECURSIVA (Flood Fill):
    Descubre la casilla actual. Si tiene 0 minas alrededor, se llama a sí
    misma sobre todas sus casillas vecinas válidas hasta encontrar bordes con números.
    """
    tamano = len(matriz_oculta)

    if fila < 0 or fila >= tamano or columna < 0 or columna >= tamano:
        return
    if matriz_visible[fila][columna] != "#":
        return
    if matriz_oculta[fila][columna] == "○":
        return

    minas_cerca = contar_minas_cercanas(matriz_oculta, fila, columna)

    if minas_cerca > 0:
        matriz_visible[fila][columna] = str(minas_cerca)
    else:
        matriz_visible[fila][columna] = " "
        for df in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if df != 0 or dc != 0:
                    descubrir_recursivo(
                        matriz_oculta, matriz_visible, fila + df, columna + dc
                    )


def verificar_victoria(matriz_oculta, matriz_visible):
    """Retorna True si todas las casillas sin mina han sido descubiertas."""
    tamano = len(matriz_oculta)
    for f in range(tamano):
        for c in range(tamano):
            if matriz_oculta[f][c] != "○" and matriz_visible[f][c] in ("#", "F"):
                return False
    return True