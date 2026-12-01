import numpy as np
import numpy.typing as npt
from typing import Any
from enum import Enum


class Cell:
    def __init__(self) -> None:
        self.north = 1
        self.east = 1
        self.south = 1
        self.west = 1


class Maze:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

        self.grid: npt.NDArray[np.object_] = np.empty((height, width),
                                                      dtype=object)

    def __getitem__(self, position: Any) -> Any:
        return self.grid[position]

    def __setitem__(self, position: Any, value: Any) -> None:
        self.grid[position] = value

    def __iter__(self) -> Any:
        return iter(self.grid)


class CellMaze(Maze):
    def __init__(self, width: int, height: int):
        super().__init__(width, height)

        for y in range(height):
            for x in range(width):
                self.grid[y, x] = Cell()


class VisitedMaze(Maze):
    def __init__(self, width: int, height: int):
        super().__init__(width, height)

        self.grid = np.empty((height, width), dtype=object)

        for x in range(width):
            for y in range(height):
                self.grid[y, x] = False


class BitMaze(Maze):
    def __init__(self, width: int, height: int):
        super().__init__(width, height)

        self.grid = np.zeros((height, width), dtype=int)


class HexMaze(Maze):
    def __init__(self, width: int, height: int):
        super().__init__(width, height)

        self.grid = np.empty((height, width), dtype=object)

        for x in range(width):
            for y in range(height):
                self.grid[y, x] = 0


class PrintMaze(Maze):
    def __init__(self, width: int, height: int):
        super().__init__(width, height)

        self.grid = np.full((height, width), " ", dtype=object)

        for x in range(width):
            for y in range(height):
                if y % 2 != 0 and x % 2 != 0:
                    if x < width - 1:
                        self.grid[y, x + 1] = "┃"
                    if y < height - 1:
                        self.grid[y + 1, x] = "━"
                self.grid[y, 0] = "┃"
                self.grid[0, x] = "━"
                self.grid[y, width - 1] = "┃"
                self.grid[height - 1, x] = "━"

        self.grid[0, 0] = "┏"
        self.grid[height - 1, 0] = "┗"
        self.grid[0, width - 1] = "┓"
        self.grid[height - 1, width - 1] = "┛"



class COLORS(Enum):
    # Basic colours
    reset = "\033[0m"
    black = "\033[38;5;16m"
    white = "\033[38;5;255m"
    red = "\033[31m"
    green = "\033[32m"
    yellow = "\033[33m"
    blue = "\033[34m"
    cyan = "\033[36m"
    magenta = "\033[35m"

    # Reds
    maroon = "\033[38;5;52m"
    darkred = "\033[38;5;88m"
    crimson = "\033[38;5;161m"
    pink = "\033[38;5;205m"

    # Greens
    lime = "\033[92m"
    forest_green = "\033[38;5;22m"
    olive = "\033[38;5;58m"
    mint = "\033[38;5;121m"
    emerald = "\033[38;5;35m"

    # Blues
    navy = "\033[38;5;17m"
    teal = "\033[38;5;30m"
    turquoise = "\033[38;5;45m"
    skyblue = "\033[38;5;117m"
    iceblue = "\033[38;5;195m"

    # Purples
    purple = "\033[38;5;129m"
    violet = "\033[38;5;93m"
    lavender = "\033[38;5;183m"
    darkpurple = "\033[38;5;53m"

    # Warm colours
    orange = "\033[38;5;208m"
    brown = "\033[38;5;130m"
    gold = "\033[38;5;220m"
    beige = "\033[38;5;223m"
    chocolate = "\033[38;5;94m"
    coral = "\033[38;5;209m"

    # Greys
    grey = "\033[90m"
    darkgrey = "\033[38;5;236m"
    lightgrey = "\033[38;5;250m"
    silver = "\033[38;5;249m"
    charcoal = "\033[38;5;234m"
