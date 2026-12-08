import sys
import numpy as np
from mazegen.models import HexMaze
from themes import Themes
from themes import COLORS
import time


def print_box(matrix: np.ndarray,
              show: bool,
              theme: Themes) -> None:
    height, width = matrix.shape
    # imprime cuadrado a cuadrado incluyendo los bordes
    for yindex in range(height):
        for xindex in range(width):
            if matrix[yindex, xindex] == "XX":
                print(theme.value["entry_point"].value, "██",
                      COLORS.reset.value, sep="", end="")
            elif matrix[yindex, xindex] == "EE":
                print(theme.value["exit_point"].value, "██",
                      COLORS.reset.value, sep="", end="")
            elif matrix[yindex, xindex] == "42":
                print(theme.value["forty_two_center"].value, "██",
                      COLORS.reset.value, sep="", end="")
            elif matrix[yindex, xindex] == "41":
                print(theme.value["around_forty_two"].value, "██",
                      COLORS.reset.value, sep="", end="")
            elif matrix[yindex, xindex] == "SS":
                if show:
                    print(theme.value["solution"].value, "██",
                          COLORS.reset.value, sep="", end="")
                else:
                    print(theme.value["background"].value, "██",
                          COLORS.reset.value, sep="", end="")
            elif matrix[yindex, xindex] == "██":
                print(theme.value["wall_color"].value, "██",
                      COLORS.reset.value, sep="", end="")
            else:
                print(theme.value["background"].value, "██",
                      COLORS.reset.value, sep="", end="")
        print("")
    if height < 15 or width < 19:
        print(COLORS.crimson.value, "\nNo room for 42 pattern!\n",
              COLORS.reset.value)


def open_cells(matrix: np.ndarray) -> None:
    height, width = matrix.shape
    # solo los impares para localizar las celdas y no las paredes
    for yindex in range(1, height, 2):
        for xindex in range(1, width, 2):
            matrix[yindex, xindex] = "  "


def animation_frame(matrix: np.ndarray,
                    theme: Themes) -> None:
    print("\033[H", end="")
    print_box(matrix, False, theme)
    sys.stdout.flush()
    time.sleep(0.01)


def open_passages(matrix: np.ndarray,
                  hex_maze: HexMaze,
                  theme: Themes,
                  animate: bool = False) -> None:
    width = hex_maze.width
    height = hex_maze.height
    for yindex in range(height):
        for xindex in range(width):
            cells = int(hex_maze[yindex, xindex], 16)
            if not cells & 2:
                # print("E", end="-")
                matrix[yindex * 2 + 1, xindex * 2 + 2] = "  "
                if animate:
                    animation_frame(matrix, theme)
                    print("\033c", end="", flush=True)
            if not cells & 4:
                # print("S", end="-")
                matrix[yindex * 2 + 2, xindex * 2 + 1] = "  "
                if animate:
                    animation_frame(matrix, theme)
                    print("\033c", end="", flush=True)



def mark_42(matrix: np.ndarray, hex_maze: HexMaze) -> None:
    width = hex_maze.width
    height = hex_maze.height
    for yindex in range(height):
        for xindex in range(width):
            cells = int(hex_maze[yindex, xindex], 16)
            if cells == 15:
                matrix[yindex * 2 + 1, xindex * 2 + 1] = "42"
                matrix[yindex * 2, xindex * 2 + 1] = "41"  # arriba
                matrix[yindex * 2 + 2, xindex * 2 + 1] = "41"  # abajo
                matrix[yindex * 2 + 1, xindex * 2] = "41"  # izq
                matrix[yindex * 2 + 1, xindex * 2 + 2] = "41"  # dcha
                matrix[yindex * 2, xindex * 2 + 2] = "41"  # arriba dcha
                matrix[yindex * 2, xindex * 2] = "41"  # arriba izq
                matrix[yindex * 2 + 2, xindex * 2] = "41"  # abajo dcha
                matrix[yindex * 2 + 2, xindex * 2 + 2] = "41"  # abajo izq


def mark_positions(matrix: np.ndarray, entry: tuple[int, int],
                   exit: tuple[int, int]) -> None:
    xentry, yentry = entry
    xexit, yexit = exit

    matrix[yentry * 2 + 1, xentry * 2 + 1] = "XX"
    matrix[yexit * 2 + 1, xexit * 2 + 1] = "EE"


def mark_solution(matrix: np.ndarray,
                  entry: tuple[int, int],
                  path: str) -> None:

    currentx, currenty = entry
    index = 0
    while index < len(path):
        match path[index]:
            case "N":
                currenty -= 1
                matrix[currenty * 2 + 2, currentx * 2 + 1] = "SS"
            case "E":
                currentx += 1
                matrix[currenty * 2 + 1, currentx * 2] = "SS"
            case "S":
                currenty += 1
                matrix[currenty * 2, currentx * 2 + 1] = "SS"
            case "W":
                currentx -= 1
                matrix[currenty * 2 + 1, currentx * 2 + 2] = "SS"
        matrix[currenty * 2 + 1, currentx * 2 + 1] = "SS"
        index += 1


def printer(hex_maze: HexMaze,
            entry_point: tuple[int, int],
            exit_point: tuple[int, int],
            solution_path: str,
            themes: Themes,
            show_solution: bool,
            animate: bool = False) -> None:
    simple_square = "██"

    # altura y anchura real para poder representar en
    # la terminal junto al borde exterior
    width = hex_maze.width * 2 + 1
    height = hex_maze.height * 2 + 1

    matrix = np.full((height, width), simple_square)

    open_cells(matrix)
    mark_42(matrix, hex_maze)
    open_passages(matrix, hex_maze, themes, animate)
    mark_solution(matrix, entry_point, solution_path)
    mark_positions(matrix, entry_point, exit_point)

    print_box(matrix, show_solution, themes)
