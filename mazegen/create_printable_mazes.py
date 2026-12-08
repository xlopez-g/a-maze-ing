from mazegen.models import CellMaze, BitMaze, HexMaze, Cell


def calculate_hex(cell: Cell) -> str:
    """Encode a cell's four walls as a single uppercase hexadecimal digit.

    Bits correspond to North (1), East (2), South (4), and West (8).

    Args:
        cell: Cell instance whose walls are encoded.

    Returns:
        str: Uppercase hexadecimal character (``"0"``–``"F"``).
    """

    result = (cell.north * 1
              + cell.east * 2
              + cell.south * 4
              + cell.west * 8
              )
    return format(result, "X")


def create_hex_maze(maze: CellMaze
                    ) -> HexMaze:
    """Convert a ``CellMaze`` into its hexadecimal representation.

    Args:
        maze: Source ``CellMaze`` grid.

    Returns:
        HexMaze: Grid of hexadecimal wall characters matching ``maze``.
    """

    width = maze.width
    height = maze.height

    hex_maze = HexMaze(width, height)

    for x in range(width):
        for y in range(height):
            hex_maze.grid[y, x] = calculate_hex(maze.grid[y, x])

    return hex_maze


def create_bit_maze(maze: CellMaze,
                    width: int,
                    height: int
                    ) -> BitMaze:
    """Convert a ``CellMaze`` into a decimal-coded ``BitMaze`` grid.

    Args:
        maze: Source ``CellMaze`` grid.
        width: Number of columns.
        height: Number of rows.

    Returns:
        BitMaze: Grid encoding North, East, South, West walls as base-10 bits.
    """

    bit_maze = BitMaze(width, height)

    for x in range(width):
        for y in range(height):
            bit_maze.grid[y, x] = (maze[y, x].north * 1
                                   + maze[y, x].east * 10
                                   + maze[y, x].south * 100
                                   + maze[y, x].west * 1000
                                   )

    return bit_maze
