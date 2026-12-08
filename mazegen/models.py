import numpy as np
import numpy.typing as npt
from typing import Any


class Cell:
    """Single maze cell storing closed/open state for each cardinal wall.

    Attributes:
        north: North wall state (``1`` = closed, ``0`` = open).
        east: East wall state (``1`` = closed, ``0`` = open).
        south: South wall state (``1`` = closed, ``0`` = open).
        west: West wall state (``1`` = closed, ``0`` = open).
    """

    def __init__(self) -> None:
        """Initialize a cell with all four walls closed."""
        self.north = 1
        self.east = 1
        self.south = 1
        self.west = 1


class Maze:
    """Base 2D grid container indexed by ``(row, col)``.

    Attributes:
        width: Number of columns in the grid.
        height: Number of rows in the grid.
        grid: 2D NumPy array backing the maze cells.
    """

    def __init__(self, width: int, height: int):
        """Initialize an empty maze grid.

        Args:
            width: Number of columns.
            height: Number of rows.
        """
        self.width = width
        self.height = height

        self.grid: npt.NDArray[np.object_] = np.empty((height, width),
                                                      dtype=object)

    def __getitem__(self, position: Any) -> Any:
        """Return the grid element at ``position``."""
        return self.grid[position]

    def __setitem__(self, position: Any, value: Any) -> None:
        """Set the grid element at ``position`` to ``value``."""
        self.grid[position] = value

    def __iter__(self) -> Any:
        """Iterate over the rows of the underlying grid."""
        return iter(self.grid)


class CellMaze(Maze):
    """Maze grid populated with ``Cell`` instances."""

    def __init__(self, width: int, height: int):
        """Initialize a ``CellMaze`` with closed ``Cell`` objects.

        Args:
            width: Number of columns.
            height: Number of rows.
        """
        super().__init__(width, height)

        for y in range(height):
            for x in range(width):
                self.grid[y, x] = Cell()


class VisitedMaze(Maze):
    """Boolean-like grid tracking visited cells during traversal."""

    def __init__(self, width: int, height: int):
        """Initialize all cells as unvisited (``False``).

        Args:
            width: Number of columns.
            height: Number of rows.
        """
        super().__init__(width, height)

        self.grid = np.empty((height, width), dtype=object)

        for x in range(width):
            for y in range(height):
                self.grid[y, x] = False


class BitMaze(Maze):
    """Integer grid for bit-packed maze representations."""

    def __init__(self, width: int, height: int):
        """Initialize a zero-filled integer maze grid.

        Args:
            width: Number of columns.
            height: Number of rows.
        """
        super().__init__(width, height)

        self.grid = np.zeros((height, width), dtype=int)


class HexMaze(Maze):
    """Grid storing hexadecimal wall strings per cell."""

    def __init__(self, width: int, height: int):
        """Initialize a hexadecimal maze grid.

        Args:
            width: Number of columns.
            height: Number of rows.
        """
        super().__init__(width, height)

        self.grid = np.empty((height, width), dtype=object)

        for x in range(width):
            for y in range(height):
                self.grid[y, x] = 0
