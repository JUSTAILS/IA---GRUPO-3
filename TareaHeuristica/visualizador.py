import tkinter as tk
from typing import Dict, List, Optional, Tuple
from busqueda import resolver_a_estrella
from entorno import Matriz, Pos


class VisualizadorLaberinto:
    def __init__(
        self,
        matriz: Matriz,
        inicio: Pos,
        meta: Pos,
        resultado: Optional[dict],
        tam_celda: int = 55,
    ):
        self.matriz = matriz
        self.inicio = inicio
        self.meta = meta
        self.resultado = resultado
        self.tam = tam_celda
        self.filas = len(matriz)
        self.cols = len(matriz[0])

        self.root = tk.Tk()
        self.root.title("Visualización de Búsqueda y Movimientos")

        self.canvas = tk.Canvas(
            self.root,
            width=self.cols * self.tam,
            height=self.filas * self.tam,
            bg="white",
        )
        self.canvas.pack(padx=10, pady=10)

        self.lbl_info = tk.Label(
            self.root,
            text="Preparando visualización...",
            font=("Arial", 11),
        )
        self.lbl_info.pack(pady=(0, 8))

        self.celdas: Dict[Pos, int] = {}
        self.dibujar_laberinto()

    def dibujar_laberinto(self) -> None:
        for fila in range(self.filas):
            for col in range(self.cols):
                x1, y1 = col * self.tam, fila * self.tam
                x2, y2 = x1 + self.tam, y1 + self.tam
                color = "#2c3e50" if self.matriz[fila][col] == 1 else "#ecf0f1"
                rect = self.canvas.create_rectangle(
                    x1, y1, x2, y2, fill=color, outline="#bdc3c7"
                )
                self.celdas[(fila, col)] = rect

        self.pintar(self.inicio, "#27ae60", "S")
        self.pintar(self.meta, "#e74c3c", "G")

    def pintar(self, pos: Pos, color: str, etiqueta: str = "") -> None:
        fila, col = pos
        self.canvas.itemconfig(self.celdas[pos], fill=color)
        if etiqueta:
            cx = col * self.tam + self.tam // 2
            cy = fila * self.tam + self.tam // 2
            self.canvas.create_text(
                cx, cy, text=etiqueta, fill="white", font=("Arial", 12, "bold")
            )

    def iniciar_animacion(self, intervalo_ms: int = 220) -> None:
        if not self.resultado:
            self.lbl_info.config(text="No se encontró un camino hacia la meta.")
            self.root.mainloop()
            return

        explorados: List[Pos] = self.resultado.get("nodos_explorados", [])
        camino: List[Pos] = self.resultado.get("camino", [])
        costo_total = self.resultado.get("costo_total", len(camino) - 1)

        def animar_exploracion(indice: int) -> None:
            if indice < len(explorados):
                pos = explorados[indice]
                if pos != self.inicio and pos != self.meta:
                    self.pintar(pos, "#85c1e9")
                self.lbl_info.config(
                    text=f"Explorando movimiento {indice + 1}/{len(explorados)}: {pos}"
                )
                self.root.after(intervalo_ms, lambda: animar_exploracion(indice + 1))
            else:
                animar_camino_final(0)

        def animar_camino_final(indice: int) -> None:
            if indice < len(camino):
                pos = camino[indice]
                if pos != self.inicio and pos != self.meta:
                    self._pintar(pos, "#f1c40f")
                self.lbl_info.config(
                    text=f"Ruta final paso {indice}/{len(camino) - 1}: {pos}"
                )
                self.root.after(intervalo_ms, lambda: animar_camino_final(indice + 1))
            else:
                self.lbl_info.config(
                    text=f"Meta alcanzada | Costo total: {costo_total} | Pasos: {len(camino) - 1}"
                )

        self.root.after(400, lambda: animar_exploracion(0))
        self.root.mainloop()


def mostrar_busqueda_en_ventana(
    matriz: Matriz,
    inicio: Pos,
    meta: Pos,
    intervalo_ms: int = 220,
    tam_celda: int = 55,
) -> None:
    resultado = resolver_a_estrella(matriz, inicio, meta)
    ventana = VisualizadorLaberinto(
        matriz=matriz,
        inicio=inicio,
        meta=meta,
        resultado=resultado,
        tam_celda=tam_celda,
    )
    ventana.iniciar_animacion(intervalo_ms=intervalo_ms)