def validar_matriz(ancho, alto, bloqueos):
    matriz = [[0 for _ in range (alto)] for _ in range(ancho)]

    for bloqueo in bloqueos:
        x = bloqueo[0] 
        y = bloqueo[1] 
        if (x >=0 and x < ancho) and (y >=0 and y < alto):
            matriz[x][y] = 1
        else:
            print("El obstaculo no esta dentro del rango de la matriz")

    
    
    return matriz

def imprimir_matriz(matriz):
    ancho = len(matriz)
    alto = len(matriz[0])
    for y in range(alto-1,-1,-1):
            for x in range(ancho):
                print(f"{matriz[x][y]}", end="\t")
            print()


def siguiente_paso(x, y, matriz, visitados):
    ancho = len(matriz)
    alto = len(matriz[0])

    movimientos = [(0, 1),
                (0, -1),
                (1, 0),
                (-1, 0)
                ]

    validos = set()

    for movimiento in movimientos:
        nx = x + movimiento[0]
        ny = y + movimiento[1]

        if (nx, ny) not in visitados:
            if (nx >=0 and nx < ancho) and (ny >=0 and ny < alto) and (matriz[nx][ny] == 0):
                validos.add((nx, ny))
                visitados.add((nx, ny))

    return validos
