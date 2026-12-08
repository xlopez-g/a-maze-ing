*This project has been created as part of the 42 curriculum by xlopez-g, khurtado.*
# MazeGen

MazeGen is a reusable Python library developed as part of the 42 A-Maze-ing project. It provides functionality for generating, solving and exporting perfect and imperfect mazes independently of the original application's visual interface.

## Requirements

- Python 3.10 or later
- NumPy

## Building the package

From the original repository root, install the build tool:

```bash
python3 -m pip install build
```

Build the wheel:

```bash
python3 -m build --wheel --outdir .
```

The generated distribution can be installed and used independently of the original application.

## Installation

Install the provided wheel using pip:

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

The required dependencies will be installed automatically.

## Basic usage

Import the `MazeGenerator` class and create a maze:

```python
from mazegen import MazeGenerator

generator = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 0),
    exit_pos=(19, 14),
    perfect=True,
    output_file="maze.txt",
    seed=42
)
```

The generator creates the maze, calculates its solution and exports the result to the specified output file.

## Configuration parameters

| Parameter | Type | Description |
|---|---|---|
| `width` | `int` | Number of columns. |
| `height` | `int` | Number of rows. |
| `entry` | `tuple[int, int]` | Entry coordinates (x, y). |
| `exit_pos` | `tuple[int, int]` | Exit coordinates (x, y). |
| `perfect` | `bool` | Determines whether the maze is perfect or imperfect. |
| `output_file` | `str` | Destination file for the generated maze. |
| `seed` | `int` or `None` | Random seed used for reproducible generation. |

Coordinates are zero-indexed. Entry and exit positions must be different and located within the maze boundaries.

Using the same configuration and seed allows the maze to be reproduced. Passing `None` as the seed enables random generation.

## Generation modes

### Perfect maze

Setting `perfect=True` generates a maze without loops, using a randomized depth-first search algorithm with backtracking.

### Imperfect maze

Setting `perfect=False` generates a maze by opening additional connections, allowing alternative routes between cells.

## Accessing the maze structure

The generated maze is accessible through the `maze` attribute:

```python
maze = generator.maze

print(maze.width)
print(maze.height)
```

Each cell contains four attributes representing its walls:

```python
cell = maze[0, 0]

print(cell.north)
print(cell.east)
print(cell.south)
print(cell.west)
```

A value of `1` represents a closed wall, while `0` represents an open passage.

The internal maze matrix uses row-column indexing:

```python
maze[y, x]
```

## Accessing the solution

The calculated solution is available through the `final_path` attribute:

```python
print(generator.final_path)
```

The solution is represented as a string containing cardinal directions:

| Character | Direction |
|---|---|
| `N` | North |
| `E` | East |
| `S` | South |
| `W` | West |

The shortest path is calculated using breadth-first search (BFS).

## Hexadecimal representation

The library provides a function to convert the generated maze into its hexadecimal representation:

```python
from mazegen import create_hex_maze

hex_maze = create_hex_maze(generator.maze)

for row in hex_maze:
    print("".join(row))
```

Each hexadecimal digit encodes the four walls of a cell:

| Direction | Bit value |
|---|---:|
| North | 1 |
| East | 2 |
| South | 4 |
| West | 8 |

## Public interface

The following components are exposed by the package:

- `MazeGenerator`: Maze generation and solving.
- `create_hex_maze`: Hexadecimal maze conversion.
- `CellMaze`: Internal maze structure.
- `HexMaze`: Hexadecimal maze structure.
- `Cell`: Individual maze cell.



## License

See the `LICENSE.md` file in the original project repository for licensing and redistribution conditions.
