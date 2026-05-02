import random

def crear_cuadricula(size):
    return [[0] * size for _ in range(size)]

def avanzar_simulacion(grid, p, f):
    size = len(grid)
    nuevo_grid = crear_cuadricula(size)
    incendios_size = 0
    arboles = 0

    for y in range(size):
        for x in range(size):
            if grid[y][x] == 0:
                if random.random() < p:
                    nuevo_grid[y][x] = 1
            elif grid[y][x] == 1:
                arboles += 1
                fuego_cerca = False
                if y > 0 and grid[y-1][x] == 2: fuego_cerca = True
                if y < size-1 and grid[y+1][x] == 2: fuego_cerca = True
                if x > 0 and grid[y][x-1] == 2: fuego_cerca = True
                if x < size-1 and grid[y][x+1] == 2: fuego_cerca = True

                if fuego_cerca:
                    nuevo_grid[y][x] = 2
                    incendios_size += 1
                elif random.random() < f:
                    nuevo_grid[y][x] = 2
                    incendios_size += 1
                else:
                    nuevo_grid[y][x] = 1
            elif grid[y][x] == 2:
                nuevo_grid[y][x] = 0

    densidad = arboles / (size * size)
    return nuevo_grid, densidad, incendios_size