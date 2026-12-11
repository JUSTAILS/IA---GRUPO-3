from typing import Tuple

Pos = Tuple[int, int]


def es_meta(actual: Pos, meta: Pos) -> bool:
    """Verifica si el nodo actual es la meta (en cuyo caso h(n) = 0)."""
    return actual == meta


def manhattan(actual: Pos, meta: Pos) -> int:
    """Calcula la distancia Manhattan: |x - x_meta| + |y - y_meta|."""
    if es_meta(actual, meta):
        return 0
    x1, y1 = actual
    x2, y2 = meta
    return abs(x1 - x2) + abs(y1 - y2)


def calcular_costo_g(g_padre: int, costo_paso: int = 1) -> int:
    """Calcula el costo acumulado g(n) desde el inicio hasta el nodo actual."""
    return g_padre + costo_paso


def calcular_f(g: int, actual: Pos, meta: Pos, modo: str = "astar") -> int:
    """
    Calcula f(n):
      - modo='astar'  -> f(n) = g(n) + h(n)
      - modo='greedy' -> f(n) = h(n)
      - modo='ucs'    -> f(n) = g(n)
    """
    h = manhattan(actual, meta)
    modo_limpio = modo.lower()

    if modo_limpio == "astar":
        return g + h
    if modo_limpio == "greedy":
        return h
    if modo_limpio == "ucs":
        return g

    raise ValueError(f"Modo no válido: '{modo}'. Usa 'astar', 'greedy' o 'ucs'.")