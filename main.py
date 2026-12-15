import os
import time
from src.interfaz import (
    AMARILLO,
    AZUL,
    CIAN,
    GRIS,
    NEGRITA,
    RESET,
    ROJO,
    VERDE,
    limpiar_pantalla,
    mostrar_instrucciones,
    mostrar_records,
    mostrar_tablero,
    seleccionar_dificultad,
)
from src.persistencia import (
    ARCHIVO_PARTIDA,
    actualizar_records,
    cargar_partida,
    eliminar_partida_guardada,
    guardar_partida,
    inicializar_archivos,
)
from src.tablero import (
    asegurar_primera_jugada,
    crear_tableros,
    descubrir_recursivo,
    verificar_victoria,
)


def ejecutar_partida(estado_inicial):
    """Controla el bucle principal de una partida activa."""
    dificultad_nombre = estado_inicial["dificultad_nombre"]
    tamano = estado_inicial["tamano"]
    minas = estado_inicial["minas"]
    matriz_oculta = estado_inicial["matriz_oculta"]
    matriz_visible = estado_inicial["matriz_visible"]
    primer_intento = estado_inicial["primer_intento"]
    tiempo_acumulado = estado_inicial["tiempo_acumulado"]

    inicio_sesion = time.time()

    while True:
        limpiar_pantalla()
        tiempo_actual = tiempo_acumulado + (time.time() - inicio_sesion)
        mostrar_tablero(matriz_visible, minas, tiempo_actual)

        print(f"{NEGRITA}Acciones disponibles:{RESET}")
        print(f"  • {VERDE}d fila col{RESET}  -> Descubrir casilla (ej: {CIAN}d 2 3{RESET})")
        print(f"  • {AMARILLO}b fila col{RESET}  -> Poner o quitar bandera (ej: {CIAN}b 2 3{RESET})")
        print(f"  • {AZUL}g{RESET}           -> Guardar partida y salir al menú")
        print(f"  • {ROJO}s{RESET}           -> Rendirse y salir\n")

        comando = input("Ingresa tu jugada: ").strip().lower().split()
        if not comando:
            continue

        accion = comando[0]

        if accion == "g":
            tiempo_final = tiempo_acumulado + (time.time() - inicio_sesion)
            estado_guardar = {
                "dificultad_nombre": dificultad_nombre,
                "tamano": tamano,
                "minas": minas,
                "matriz_oculta": matriz_oculta,
                "matriz_visible": matriz_visible,
                "primer_intento": primer_intento,
                "tiempo_acumulado": tiempo_final,
            }
            guardar_partida(estado_guardar)
            print(f"\n{VERDE}✔ Partida guardada correctamente.{RESET}")
            input("Presiona Enter para volver al menú...")
            return

        if accion == "s":
            tiempo_final = tiempo_acumulado + (time.time() - inicio_sesion)
            eliminar_partida_guardada()
            actualizar_records(dificultad_nombre, False, tiempo_final)
            print(f"\n{AMARILLO}Te has rendido.{RESET}")
            input("Presiona Enter para continuar...")
            return

        if accion not in ("d", "b") or len(comando) != 3:
            input(f"{ROJO}Formato inválido.{RESET} Usa 'd fila col' o 'b fila col'. Enter...")
            continue

        if not (comando[1].isdigit() and comando[2].isdigit()):
            input(f"{ROJO}Las coordenadas deben ser números.{RESET} Presiona Enter...")
            continue

        fila = int(comando[1]) - 1
        columna = int(comando[2]) - 1

        if not (0 <= fila < tamano and 0 <= columna < tamano):
            input(f"{ROJO}Coordenadas fuera de rango (1 a {tamano}).{RESET} Presiona Enter...")
            continue

        if accion == "b":
            if primer_intento:
                input(f"{AMARILLO}Descubre primero una casilla ('d') antes de poner banderas.{RESET} Enter...")
                continue

            if matriz_visible[fila][columna] == "#":
                matriz_visible[fila][columna] = "F"
            elif matriz_visible[fila][columna] == "F":
                matriz_visible[fila][columna] = "#"
            else:
                input(f"{AMARILLO}No puedes poner bandera en una casilla descubierta.{RESET} Enter...")
                continue

        elif accion == "d":
            celda_actual = matriz_visible[fila][columna]

            if celda_actual == "F":
                input(f"{AMARILLO}Quita la bandera primero antes de descubrir.{RESET} Enter...")
                continue

            if celda_actual != "#":
                input(f"{AMARILLO}Esa casilla ya está descubierta.{RESET} Enter...")
                continue

            else:
                if primer_intento:
                    asegurar_primera_jugada(matriz_oculta, fila, columna)
                    primer_intento = False

                if matriz_oculta[fila][columna] == "○":
                    tiempo_final = tiempo_acumulado + (time.time() - inicio_sesion)
                    limpiar_pantalla()
                    mostrar_tablero(
                        matriz_visible, minas, tiempo_final, matriz_oculta=matriz_oculta
                    )
                    print(f"{ROJO}{NEGRITA}💥 ¡BOOM! Has descubierto una mina. Fin del juego.{RESET}\n")
                    eliminar_partida_guardada()
                    actualizar_records(dificultad_nombre, False, tiempo_final)
                    input("Presiona Enter para volver al menú...")
                    return

                descubrir_recursivo(matriz_oculta, matriz_visible, fila, columna)

        if verificar_victoria(matriz_oculta, matriz_visible):
            tiempo_final = tiempo_acumulado + (time.time() - inicio_sesion)
            limpiar_pantalla()
            mostrar_tablero(matriz_visible, minas, tiempo_final)
            print(
                f"{VERDE}{NEGRITA}🏆 ¡FELICIDADES! Despejaste el tablero en "
                f"{round(tiempo_final, 2)} segundos.{RESET}\n"
            )
            eliminar_partida_guardada()
            actualizar_records(dificultad_nombre, True, tiempo_final)
            input("Presiona Enter para volver al menú...")
            return


def menu_principal():
    """Punto de entrada y menú interactivo del programa."""
    inicializar_archivos()

    while True:
        limpiar_pantalla()
        hay_guardada = os.path.exists(ARCHIVO_PARTIDA)
        etiqueta_cargar = (
            f"{VERDE}(Disponible){RESET}" if hay_guardada else f"{GRIS}(Sin partida){RESET}"
        )

        print(f"\n{CIAN}{NEGRITA}╔══════════════════════════════════════╗{RESET}")
        print(f"{CIAN}{NEGRITA}║       💣   BUSCAMINAS UNAL   💣      ║{RESET}")
        print(f"{CIAN}{NEGRITA}╚══════════════════════════════════════╝{RESET}\n")
        print(f"  {VERDE}1.{RESET} Nueva partida")
        print(f"  {VERDE}2.{RESET} Continuar partida guardada {etiqueta_cargar}")
        print(f"  {VERDE}3.{RESET} Ver récords y estadísticas")
        print(f"  {VERDE}4.{RESET} Instrucciones")
        print(f"  {ROJO}5.{RESET} Salir\n")

        opcion = input("Selecciona una opción (1-5): ").strip()

        if opcion == "1":
            config = seleccionar_dificultad()
            if config:
                oculta, visible = crear_tableros(config["tamano"], config["minas"])
                estado = {
                    "dificultad_nombre": config["nombre"],
                    "tamano": config["tamano"],
                    "minas": config["minas"],
                    "matriz_oculta": oculta,
                    "matriz_visible": visible,
                    "primer_intento": True,
                    "tiempo_acumulado": 0.0,
                }
                ejecutar_partida(estado)

        elif opcion == "2":
            estado = cargar_partida()
            if estado:
                ejecutar_partida(estado)
            else:
                input(f"{AMARILLO}No hay ninguna partida guardada válida.{RESET} Presiona Enter...")

        elif opcion == "3":
            mostrar_records()

        elif opcion == "4":
            mostrar_instrucciones()

        elif opcion == "5":
            print(f"\n{CIAN}¡Gracias por jugar Buscaminas! Hasta pronto.{RESET}\n")
            break
        else:
            input(f"{ROJO}Opción no válida.{RESET} Presiona Enter para intentar de nuevo...")


if __name__ == "__main__":
    menu_principal()