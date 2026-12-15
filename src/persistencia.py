import json
import os

RUTA_DATA = "data"
ARCHIVO_RECORDS = os.path.join(RUTA_DATA, "records_buscaminas.json")
ARCHIVO_PARTIDA = os.path.join(RUTA_DATA, "partida_guardada.json")

CLAVES_PARTIDA = {
    "dificultad_nombre",
    "tamano",
    "minas",
    "matriz_oculta",
    "matriz_visible",
    "primer_intento",
    "tiempo_acumulado",
}


def datos_records_por_defecto():
    return {
        "partidas_jugadas": 0,
        "partidas_ganadas": 0,
        "mejores_tiempos": {},
    }


def asegurar_directorio():
    """Garantiza que exista la carpeta data/ antes de leer o escribir."""
    os.makedirs(RUTA_DATA, exist_ok=True)


def inicializar_archivos():
    """Crea el archivo de récords con estructura inicial si no existe."""
    asegurar_directorio()
    if not os.path.exists(ARCHIVO_RECORDS):
        with open(ARCHIVO_RECORDS, "w", encoding="utf-8") as archivo:
            json.dump(datos_records_por_defecto(), archivo, indent=4)


def leer_records():
    """Lee y retorna las estadísticas desde el archivo JSON de forma segura."""
    inicializar_archivos()
    defecto = datos_records_por_defecto()
    try:
        with open(ARCHIVO_RECORDS, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if not isinstance(datos, dict):
            raise ValueError("Formato de récords inválido")
        return {
            "partidas_jugadas": datos.get("partidas_jugadas", 0),
            "partidas_ganadas": datos.get("partidas_ganadas", 0),
            "mejores_tiempos": datos.get("mejores_tiempos", {}),
        }
    except (json.JSONDecodeError, OSError, ValueError):
        try:
            with open(ARCHIVO_RECORDS, "w", encoding="utf-8") as archivo:
                json.dump(defecto, archivo, indent=4)
        except OSError:
            pass
        return defecto


def actualizar_records(dificultad_nombre, gano, tiempo_segundos):
    """Actualiza el conteo de partidas y guarda el mejor tiempo si hubo victoria."""
    records = leer_records()
    records["partidas_jugadas"] += 1

    if gano:
        records["partidas_ganadas"] += 1
        mejor_actual = records["mejores_tiempos"].get(dificultad_nombre)
        if mejor_actual is None or tiempo_segundos < mejor_actual:
            records["mejores_tiempos"][dificultad_nombre] = round(tiempo_segundos, 2)

    with open(ARCHIVO_RECORDS, "w", encoding="utf-8") as archivo:
        json.dump(records, archivo, indent=4)


def guardar_partida(estado):
    """Guarda el estado actual del tablero en un archivo para continuar luego."""
    asegurar_directorio()
    with open(ARCHIVO_PARTIDA, "w", encoding="utf-8") as archivo:
        json.dump(estado, archivo, indent=4)


def cargar_partida():
    """Carga una partida guardada si existe y es válida; retorna None si no."""
    if not os.path.exists(ARCHIVO_PARTIDA):
        return None
    try:
        with open(ARCHIVO_PARTIDA, "r", encoding="utf-8") as archivo:
            estado = json.load(archivo)
        if not isinstance(estado, dict) or not CLAVES_PARTIDA.issubset(estado.keys()):
            return None
        return estado
    except (json.JSONDecodeError, OSError):
        return None


def eliminar_partida_guardada():
    """Elimina el archivo de partida guardada cuando el juego termina."""
    if os.path.exists(ARCHIVO_PARTIDA):
        os.remove(ARCHIVO_PARTIDA)