💣 Buscaminas - Proyecto Final de Programación de Computadores

Implementación modular en Python del clásico juego Buscaminas, ejecutado por consola con diseño visual en colores ANSI, despeje recursivo en cascada y persistencia de datos en archivos JSON.

Características principales
- 6 niveles de dificultad: Desde Fácil (5x5 con 4 minas) hasta Extremo (10x10 con 30 minas).
- Primera jugada segura: Si el jugador selecciona una mina en el primer turno, esta se reubica automáticamente.
- Despeje recursivo (`descubrir_recursivo`): Al descubrir una casilla sin minas adyacentes (`0`), se expande recursivamente por las 8 direcciones hasta encontrar casillas fronterizas con números.
- Persistencia en archivos JSON: Guarda estadísticas históricas, mejores tiempos por dificultad (`data/records_buscaminas.json`) y permite pausar/reanudar partidas (`data/partida_guardada.json`).

Requisitos y ejecución
- Python 3.8 o superior (no requiere librerías externas).

```bash
python3 main.py
