import heapq
from typing import Dict, List, Optional, Set, Tuple
from entorno import Matriz, Pos, validar_laberinto, vecinos_validos
from heuristicas import calcular_f, manhattan


def reconstruir_camino(padres: Dict[Pos, Pos], actual: Pos) -> List[Pos]:
    ruta = [actual]
    while actual in padres:
        actual = padres[actual]
        ruta.append(actual)
    ruta.reverse()
    return ruta


def resolver_a_estrella(matriz: Matriz, inicio: Pos, meta: Pos) -> Optional[dict]:
    validar_laberinto(matriz, inicio, meta)

    frontera: List[Tuple[int, int, Pos]] = []
    orden = 0
    heapq.heappush(frontera, (manhattan(inicio, meta), orden, inicio))

    padres: Dict[Pos, Pos] = {}
    g_costo: Dict[Pos, int] = {inicio: 0}
    cerrados: Set[Pos] = set()
    explorados: List[Pos] = []

    while frontera:
        _, _, actual = heapq.heappop(frontera)
        if actual in cerrados:
            continue

        cerrados.add(actual)
        explorados.append(actual)

        if actual == meta:
            camino = reconstruir_camino(padres, actual)
            return {
                "camino": camino,
                "costo_total": g_costo[meta],
                "pasos": len(camino) - 1,
                "nodos_explorados": explorados,
            }

        for vecino in vecinos_validos(matriz, actual):
            if vecino in cerrados:
                continue
            nuevo_g = g_costo[actual] + 1
            if nuevo_g < g_costo.get(vecino, float("inf")):
                padres[vecino] = actual
                g_costo[vecino] = nuevo_g
                orden += 1
                f_val = calcular_f(nuevo_g, vecino, meta)
                heapq.heappush(frontera, (f_val, orden, vecino))

    return None