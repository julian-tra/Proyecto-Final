import os
from src.persistencia import leer_records

RESET = "\033[0m"
NEGRITA = "\033[1m"
ROJO = "\033[91m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
AZUL = "\033[94m"
MAGENTA = "\033[95m"
CIAN = "\033[96m"
GRIS = "\033[90m"

COLORES_NUMEROS = {
    1: AZUL,
    2: VERDE,
    3: ROJO,
    4: MAGENTA,
    5: AMARILLO,
    6: CIAN,
    7: NEGRITA,
    8: GRIS,
}

DIFICULTADES = {
    1: {"nombre": "Fácil", "tamano": 5, "minas": 4},
    2: {"nombre": "Medio", "tamano": 6, "minas": 6},
    3: {"nombre": "Difícil", "tamano": 7, "minas": 8},
    4: {"nombre": "Avanzado", "tamano": 8, "minas": 12},
    5: {"nombre": "Experto", "tamano": 9, "minas": 18},
    6: {"nombre": "Extremo", "tamano": 10, "minas": 30},
}


def limpiar_pantalla():
    """Limpia la consola según el sistema operativo."""
    os.system("cls" if os.name == "nt" else "clear")


def formatear_celda(valor):
    """Aplica color y estilo visual a cada símbolo del tablero."""
    if valor == "#":
        return f"{GRIS}■{RESET}"
    if valor == "F":
        return f"{AMARILLO}{NEGRITA}⚑{RESET}"
    if valor in ("○", "X"):
        return f"{ROJO}{NEGRITA}✹{RESET}"
    if valor == " ":
        return "·"
    if valor.isdigit():
        num = int(valor)
        color = COLORES_NUMEROS.get(num, RESET)
        return f"{color}{NEGRITA}{num}{RESET}"
    return valor


def mostrar_tablero(matriz_visible, minas_totales, tiempo_transcurrido, matriz_oculta=None):
    """Dibuja el tablero en consola con encabezados de fila/columna y panel de estado."""
    tamano = len(matriz_visible)
    banderas = sum(fila.count("F") for fila in matriz_visible)
    minas_restantes = minas_totales - banderas

    print(f"\n{CIAN}{NEGRITA}╔══════════════════════════════════════╗{RESET}")
    print(f"{CIAN}{NEGRITA}║         💣   BUSCAMINAS   💣         ║{RESET}")
    print(f"{CIAN}{NEGRITA}╚══════════════════════════════════════╝{RESET}")
    print(
        f"  {AMARILLO}⚑ Minas restantes:{RESET} {minas_restantes}   |   "
        f"{CIAN}⏱ Tiempo:{RESET} {int(tiempo_transcurrido)}s\n"
    )

    encabezado = "     " + " ".join(f"{c + 1:^3}" for c in range(tamano))
    borde_sup = "    ┌" + "───┬" * (tamano - 1) + "───┐"
    borde_med = "    ├" + "───┼" * (tamano - 1) + "───┤"
    borde_inf = "    └" + "───┴" * (tamano - 1) + "───┘"

    print(f"{NEGRITA}{encabezado}{RESET}")
    print(f"{GRIS}{borde_sup}{RESET}")

    for f in range(tamano):
        celdas_formateadas = []
        for c in range(tamano):
            if matriz_oculta and matriz_oculta[f][c] == "○":
                simbolo = formatear_celda("X")
            else:
                simbolo = formatear_celda(matriz_visible[f][c])
            celdas_formateadas.append(f" {simbolo} ")

        fila_str = f"{GRIS}│{RESET}".join(celdas_formateadas)
        print(f" {NEGRITA}{f + 1:>2}{RESET} {GRIS}│{RESET}{fila_str}{GRIS}│{RESET}")
        if f < tamano - 1:
            print(f"{GRIS}{borde_med}{RESET}")

    print(f"{GRIS}{borde_inf}{RESET}\n")


def seleccionar_dificultad():
    """Muestra el submenú de dificultad y valida la elección."""
    while True:
        limpiar_pantalla()
        print(f"\n{CIAN}{NEGRITA}=== SELECCIONA LA DIFICULTAD ==={RESET}\n")
        for clave, info in DIFICULTADES.items():
            t = info["tamano"]
            m = info["minas"]
            print(f"  {VERDE}{clave}.{RESET} {info['nombre']:<10} ({t} x {t}  -  {m} minas)")
        print(f"  {ROJO}0.{RESET} Volver al menú principal\n")

        opcion = input("Introduce el número de la dificultad: ").strip()
        if opcion.isdigit():
            opcion_num = int(opcion)
            if opcion_num == 0:
                return None
            if opcion_num in DIFICULTADES:
                return DIFICULTADES[opcion_num]
        input(f"{ROJO}Entrada inválida.{RESET} Presiona Enter para intentar de nuevo...")


def mostrar_records():
    """Muestra las estadísticas y mejores tiempos leídos del archivo."""
    limpiar_pantalla()
    records = leer_records()
    print(f"\n{CIAN}{NEGRITA}╔══════════════════════════════════════╗{RESET}")
    print(f"{CIAN}{NEGRITA}║       🏆 RÉCORDS Y ESTADÍSTICAS      ║{RESET}")
    print(f"{CIAN}{NEGRITA}╚══════════════════════════════════════╝{RESET}\n")
    print(f"  • Partidas jugadas : {NEGRITA}{records['partidas_jugadas']}{RESET}")
    print(f"  • Partidas ganadas : {VERDE}{NEGRITA}{records['partidas_ganadas']}{RESET}\n")
    print(f"  {AMARILLO}{NEGRITA}Mejores tiempos por dificultad:{RESET}")

    tiempos = records.get("mejores_tiempos", {})
    if not tiempos:
        print(f"    {GRIS}Aún no hay victorias registradas.{RESET}")
    else:
        for dif, seg in tiempos.items():
            print(f"    - {dif:<12}: {CIAN}{seg} segundos{RESET}")

    print()
    input("Presiona Enter para volver al menú...")


def mostrar_instrucciones():
    """Muestra las reglas del juego en consola."""
    limpiar_pantalla()
    print(f"\n{CIAN}{NEGRITA}=== INSTRUCCIONES DE BUSCAMINAS ==={RESET}\n")
    print("  1. El objetivo es descubrir todas las casillas sin detonar ninguna mina.")
    print("  2. Los números indican cuántas minas hay en las 8 casillas vecinas.")
    print("  3. Si descubres una casilla sin minas alrededor, se despejarán")
    print("     automáticamente las casillas vacías conectadas (recursividad).")
    print("  4. Tu primera jugada siempre es segura: nunca perderás en el primer turno.")
    print(f"  5. Usa {VERDE}'d fila col'{RESET} para descubrir y {AMARILLO}'b fila col'{RESET} para marcar banderas.\n")
    input("Presiona Enter para volver al menú...")