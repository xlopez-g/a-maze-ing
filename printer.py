import sys
import numpy as np
from mazegen.models import HexMaze
from themes import Themes
from themes import COLORS
import time


def print_box(matrix: np.ndarray,
              show: bool,
              theme: Themes) -> None:
    """Render the expanded character matrix to the terminal using ANSI colors.

    Prints a notice when the maze is too small to fit the '42' pattern.

    Args:
        matrix: 2D array containing cell, wall, marker, and path tokens.
        show: Whether to display the solution path.
        theme: Active color theme from ``Themes``.
    """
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
    """Clear cell interior positions (odd indices) in the display matrix.

    Args:
        matrix: 2D display matrix to update in place.
    """
    height, width = matrix.shape
    # solo los impares para localizar las celdas y no las paredes
    for yindex in range(1, height, 2):
        for xindex in range(1, width, 2):
            matrix[yindex, xindex] = "  "


def animation_frame(matrix: np.ndarray,
                    theme: Themes) -> None:
    """Draw a single animation frame at the top-left of the terminal.

    Args:
        matrix: Current 2D display matrix state.
        theme: Active color theme from ``Themes``.
    """
    print("\033[H", end="")
    print_box(matrix, False, theme)
    sys.stdout.flush()
    time.sleep(0.01)


def open_passages(matrix: np.ndarray,
                  hex_maze: HexMaze,
                  theme: Themes,
                  animate: bool = False) -> None:
    """Carve open passages in the display matrix from hexadecimal wall data.

    Args:
        matrix: 2D display matrix to update in place.
        hex_maze: Hexadecimal maze grid encoding closed walls per cell.
        theme: Active color theme used when ``animate`` is ``True``.
        animate: Whether to render incremental carving frames.
    """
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
    """Mark fully closed cells (``F``) and their borders for the '42' pattern.

    Args:
        matrix: 2D display matrix to update in place.
        hex_maze: Hexadecimal maze grid encoding closed walls per cell.
    """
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
    """Place entry and exit markers in the display matrix.

    Args:
        matrix: 2D display matrix to update in place.
        entry: Entry coordinates as ``(x, y)``.
        exit: Exit coordinates as ``(x, y)``.
    """
    xentry, yentry = entry
    xexit, yexit = exit

    matrix[yentry * 2 + 1, xentry * 2 + 1] = "XX"
    matrix[yexit * 2 + 1, xexit * 2 + 1] = "EE"


def mark_solution(matrix: np.ndarray,
                  entry: tuple[int, int],
                  path: str) -> None:
    """Trace the solution path onto the display matrix.

    Args:
        matrix: 2D display matrix to update in place.
        entry: Entry coordinates as ``(x, y)``.
        path: Sequence of cardinal moves (``N``, ``E``, ``S``, ``W``).
    """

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
    """Build the visual representation matrix and print the maze.

    Args:
        hex_maze: Hexadecimal representation of the maze.
        entry_point: Entry coordinates as ``(x, y)``.
        exit_point: Exit coordinates as ``(x, y)``.
        solution_path: Shortest path string from entry to exit.
        themes: Selected color theme from ``Themes``.
        show_solution: Whether to render the solution path.
        animate: Whether to animate opening passages.
    """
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
