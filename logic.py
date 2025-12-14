"""Plantilla con las funciones que el alumnado debe completar para M3.

La capa gráfica llama a estas funciones para mover el estado del juego. No es
necesario crear clases; basta con manipular listas, diccionarios y tuplas.
"""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

STATE_HIDDEN = "hidden"
STATE_VISIBLE = "visible"
STATE_FOUND = "found"

Card = Dict[str, str]
Board = List[List[Card]]
Position = Tuple[int, int]
GameState = Dict[str, object]


def build_symbol_pool(rows: int, cols: int) -> List[str]:
    """Crea la lista de símbolos necesaria para rellenar todo el tablero.

    Sugerencia: parte de un listado básico de caracteres y duplícalo tantas
    veces como parejas necesites. Después baraja el resultado.
    """
    total_cells = rows * cols
    total_pairs = total_cells // 2

    # Generamos símbolos simples: A, B, C, ...
    symbols: List[str] = []
    for i in range(total_pairs):
        symbols.append(chr(ord("A") + i))

    # Duplicamos para crear parejas y barajamos
    pool = symbols * 2
    random.shuffle(pool)
    return pool



def create_game(rows: int, cols: int) -> GameState:
    """Genera el diccionario con el estado inicial del juego.

    El estado debe incluir:
    - ``board``: lista de listas con cartas (cada carta es un dict con
      ``symbol`` y ``state``).
    - ``pending``: lista de posiciones descubiertas en el turno actual.
    - ``moves``: contador de movimientos realizados.
    - ``matches``: parejas acertadas.
    - ``total_pairs``: número total de parejas disponibles.
    - ``rows`` / ``cols``: dimensiones del tablero.
    """
    symbols = build_symbol_pool(rows, cols)

    board: Board = []
    idx = 0
    for r in range(rows):
        row: List[Card] = []
        for c in range(cols):
            row.append({
                "symbol": symbols[idx],
                "state": STATE_HIDDEN
            })
            idx += 1
        board.append(row)

    return {
        "board": board,
        "pending": [],
        "moves": 0,
        "matches": 0,
        "total_pairs": (rows * cols) // 2,
        "rows": rows,
        "cols": cols
    }


def reveal_card(game: GameState, row: int, col: int) -> bool:
    """Intenta descubrir la carta ubicada en ``row``, ``col``.

    Debe devolver ``True`` si el estado ha cambiado (es decir, la carta estaba
    oculta y ahora está visible) y ``False`` en cualquier otro caso. No permitas
    dar la vuelta a más de dos cartas simultáneamente.
    """
    board: Board = game["board"]
    pending: List[Position] = game["pending"]

    # No permitir más de dos cartas visibles
    if len(pending) >= 2:
        return False

    # Coordenadas fuera del tablero
    if row < 0 or col < 0:
        return False
    if row >= len(board) or col >= len(board[0]):
        return False

    card = board[row][col]

    # Solo se pueden girar cartas ocultas
    if card["state"] != STATE_HIDDEN:
        return False

    card["state"] = STATE_VISIBLE
    pending.append((row, col))
    return True


def resolve_pending(game: GameState) -> Tuple[bool, bool]:
    """Resuelve el turno si hay dos cartas pendientes.

    Devuelve una tupla ``(resuelto, pareja_encontrada)``. Este método debe
    ocultar las cartas si son diferentes o marcarlas como ``found`` cuando
    coincidan. Además, incrementa ``moves`` y ``matches`` según corresponda.
    """
    pending: List[Position] = game["pending"]
    board: Board = game["board"]

    # Solo resolvemos si hay exactamente dos cartas
    if len(pending) != 2:
        return False, False

    (r1, c1), (r2, c2) = pending
    card1 = board[r1][c1]
    card2 = board[r2][c2]

    # Cada resolución cuenta como un movimiento
    game["moves"] += 1

    if card1["symbol"] == card2["symbol"]:
        # Pareja encontrada
        card1["state"] = STATE_FOUND
        card2["state"] = STATE_FOUND
        game["matches"] += 1
        found = True
    else:
        # No coinciden → se vuelven a ocultar
        card1["state"] = STATE_HIDDEN
        card2["state"] = STATE_HIDDEN
        found = False

    # Limpiamos pendientes para el siguiente turno
    pending.clear()
    return True, found



def has_won(game: GameState) -> bool:
    """Indica si se han encontrado todas las parejas."""

    return game["matches"] == game["total_pairs"]
