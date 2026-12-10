*This project has been created as part of the 42 curriculum by xlopez-g, khurtado.*

# A-Maze-ing

## Description

**A-Maze-ing** is a maze generator, solver, and visualizer written in Python. Given a plain-text configuration file, it generates either a **perfect maze** (a single unique path between entry and exit, with no loops) or an **imperfect playable maze** designed for a Pac-Man-like board (multiple independent routes, open corners and center, no `3x3` open areas, and no dead-ends).

The program exports the generated maze and its shortest solution path to an output file using a compact hexadecimal wall encoding, renders the maze directly in the terminal with customizable color themes, and packages the core generation logic into an independent, pip-installable library (`mazegen`).

---

## Instructions

### Requirements

- Python `3.10` or later
- `pip` and `venv` (standard library)
- Dependencies listed in `requirements.txt`: `numpy`, `pydantic`, `flake8`, `mypy`, `build`

### Installation

Create the virtual environment and install all dependencies:

```bash
make install
```

### Execution

Run the program with the default configuration file (`config.txt`):

```bash
make run
```

Or specify any custom configuration file:

```bash
.venv/bin/python3 a_maze_ing.py path/to/config.txt
```

Once launched, the terminal displays the maze and an interactive menu:

1. **Generate another maze** (regenerates with an animated transition)
2. **Show/Hide solution** (toggles the shortest BFS path)
3. **Change maze theme** (rotates through 6 color palettes, including `"42"` pattern colors)
4. **Exit**

### Useful Makefile Commands

- `make debug` — Run `a_maze_ing.py` under Python's debugger (`pdb`).
- `make lint` — Run `flake8` and `mypy` with the project's mandatory flags.
- `make lint-strict` — Run `flake8` and `mypy --strict`.
- `make clean` — Remove cache and build artifacts (`__pycache__`, `.mypy_cache`, `build/`, `dist/`, `*.egg-info`).
- `make build` — Build the `mazegen` wheel package (`.whl`) into the repository root.
- `make install-package` — Build and install the `mazegen` wheel into the virtual environment.

---

## Configuration File Format

The configuration file is a plain-text file containing one `KEY=VALUE` pair per line. Empty lines and lines starting with `#` are ignored.

### Keys

| Key | Required | Type / Format | Constraints | Description |
|---|---|---|---|---|
| `WIDTH` | Yes | Integer | `3 <= WIDTH <= 100` | Maze width in cells (columns). |
| `HEIGHT` | Yes | Integer | `3 <= HEIGHT <= 100` | Maze height in cells (rows). |
| `ENTRY` | Yes | `x,y` | `0 <= x < WIDTH`, `0 <= y < HEIGHT`, not inside `"42"` | Entry coordinates (0-indexed). |
| `EXIT` | Yes | `x,y` | `0 <= x < WIDTH`, `0 <= y < HEIGHT`, `EXIT != ENTRY`, not inside `"42"` | Exit coordinates (0-indexed). |
| `OUTPUT_FILE` | Yes | String | Ends with `.txt`, not `config.txt`, does not start with `.` | Output filename for the exported maze. |
| `PERFECT` | Yes | `True` or `False` | Exact case (`True` / `False`) | `True` for a perfect maze; `False` for a braided Pac-Man board. |
| `SEED` | No | Integer or `None` | `SEED >= 0` or `None` | Seed for reproducible generation (`None` for random). |

### Example `config.txt`

```ini
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
PERFECT=True
OUTPUT_FILE=maze.txt
SEED=0
```

### Output File Format

Each cell is encoded as a single uppercase hexadecimal digit (`0`–`F`), where each bit represents a closed wall (`1` = closed, `0` = open):

- Bit `0` (`1`): North
- Bit `1` (`2`): East
- Bit `2` (`4`): South
- Bit `3` (`8`): West

The grid is written row by row, followed by an empty line and three footer lines: entry `(x,y)`, exit `(x,y)`, and the shortest path using `N`, `E`, `S`, `W`.

---

## Maze Generation Algorithm & Technical Choices

### Chosen Algorithms

1. **Perfect Mode (`PERFECT=True`) — Randomized Depth-First Search (Recursive Backtracker):**
   - Starts at `ENTRY`, marks the centered `"42"` pattern cells (for `WIDTH >= 9` and `HEIGHT >= 7`) as pre-visited so they remain completely closed (`F`), and carves passages iteratively using an explicit stack and a seeded `random.Random(seed)` instance.
2. **Imperfect / Playable Mode (`PERFECT=False`) — Braided Post-Processing:**
   - Starts from the perfect spanning tree, ensures all four corners have open passages, and iterates over dead-end cells (cells with 3 closed walls), opening additional walls toward non-`"42"` neighbors while rejecting any opening that would create a `3x3` open area.
3. **Shortest Path Solver — Breadth-First Search (BFS):**
   - Guarantees finding the shortest valid path between `ENTRY` and `EXIT` in both perfect and imperfect mazes.

### Why These Algorithms

- **Iterative Recursive Backtracker** avoids Python recursion depth limits on large grids, guarantees full connectivity (a spanning tree with zero loops), is straightforward to seed for deterministic reproduction, and naturally isolates the `"42"` cells.
- **Dead-end braiding with `3x3` validation** converts the spanning tree into a Pac-Man-ready board with multiple independent routes and **0 real dead-ends** (validated with `maze_analyzer.py --max-dead-ends 0`), while preserving the no-`3x3`-open-area constraint.

### Features & Bonuses Implemented

- **Zero dead-end braiding (`PERFECT=False`)**: Removes real dead-ends so a chased player is never trapped.
- **Animated maze rendering**: Visual passage-carving animation when regenerating a maze in the terminal.
- **6 color themes**: Rotatable terminal color palettes (`default`, `forest`, `cyberpunk`, `arctic`, `monochrome`, `toxic`) including distinct styling for the `"42"` pattern.

---

## Reusable Code (`mazegen`)

The maze generation, data models, hexadecimal conversion, and BFS solver are decoupled from the CLI/rendering layer inside the standalone `mazegen` package (`mazegen/`), configured via `pyproject.toml` and licensed under [LICENSE.md](LICENSE.md) (MIT License) to allow reuse and distribution in future projects.

### Building and Installing `mazegen`

```bash
python3 -m pip install build
python3 -m build --wheel --outdir .
pip install mazegen-1.0.0-py3-none-any.whl
```

### Quick Documentation

#### Instantiate and use `MazeGenerator` with custom parameters

```python
from mazegen import MazeGenerator, create_hex_maze

generator = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 0),
    exit_pos=(19, 14),
    perfect=False,
    output_file="maze.txt",
    seed=42,
)
```

Pass `seed=None` for non-deterministic generation and `perfect=True` for a single-path perfect maze.

#### Access the generated structure and solution

```python
# Access the CellMaze structure (indexed as maze[y, x])
maze = generator.maze
print(f"Dimensions: {maze.width}x{maze.height}")

cell = maze[0, 0]
print(cell.north, cell.east, cell.south, cell.west)  # 1 = closed wall, 0 = open

# Convert to hexadecimal wall matrix
hex_maze = create_hex_maze(maze)
for row in hex_maze:
    print("".join(row))

# Access the shortest solution path from entry to exit
print("Shortest path:", generator.final_path)
```

For full library details, see [mazegen/README.md](mazegen/README.md).

---

## Team and Project Management

<!-- Revisad esta sección y ajustadla si queréis precisar detalles internos de vuestra organización -->

### Team Roles

- **`xlopez-g`**: Configuration parsing and validation (`parser.py`), CLI entry point (`a_maze_ing.py`), core maze generation and BFS solving algorithms (`mazegen/MazeGenerator.py`, `directions.py`, `neighbours.py`, `create_printable_mazes.py`).
- **`khurtado`**: Data models (`mazegen/models.py`), terminal ASCII/ANSI visualization and animation (`printer.py`), color themes (`themes.py`), interactive menu (`menu.py`), `Makefile` automation, and `mazegen` packaging (`pyproject.toml`, `mazegen/README.md`, `LICENSE.md`).

### Planning and Evolution

1. **Initial plan**: Build a monolithic prototype to validate the wall-bit encoding, `"42"` pattern placement, and BFS pathfinding, then split responsibilities between parsing/generation and terminal display.
2. **Evolution**: After validating the core algorithm, the codebase was refactored around the `MazeGenerator` class and `CellMaze`/`HexMaze` models, moved into the installable `mazegen` package, and extended with dead-end elimination for `PERFECT=False`, terminal color themes, and regeneration animation.

### Retrospective

- **What worked well**: Splitting generation from rendering early made packaging `mazegen` straightforward; validating outputs continuously with `maze_analyzer.py` and `mypy --strict` caught coordinate `(x, y)` vs `(y, x)` mismatches and edge cases early.
- **What could be improved**: Adding automated unit tests (`pytest`/`unittest`) from the start and decoupling file output from `MazeGenerator.__init__` so callers can generate mazes purely in memory if desired. We could also wanted to implement a "playable" version but decided not to due to time constraints.

### Tools Used

- **Language & Libraries**: Python 3.12, NumPy, Pydantic
- **Quality & Debugging**: `flake8`, `mypy` (`--strict`), `pdb`, `maze_analyzer.py`
- **Packaging & VCS**: `setuptools`, `build`, `venv`, Git / GitHub

---

## Resources

### References

- Jamis Buck, *Mazes for Programmers* & [The Buckblog: Maze Generation](https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap) — Recursive Backtracker and maze braiding concepts.
- [Think Labyrinth: Maze Algorithms](https://www.astrolog.org/labyrnth/algrithm.htm) — Overview of spanning trees, loops, and dead-end removal.
- [Breadth-first search (Wikipedia)](https://en.wikipedia.org/wiki/Breadth-first_search) — Shortest-path search on unweighted grid graphs.
- [Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/) — Building `.whl` distributions with `pyproject.toml` and `setuptools`.
- [Pydantic Documentation](https://docs.pydantic.dev/) & [NumPy Documentation](https://numpy.org/doc/).
- [Terminal colors](https://xterm.codes/?utm_source=chatgpt.com&syntax=octal&lang=python&target=bg)
- [License](https://choosealicense.com/licenses/mit/?utm_source)
- [Visualizer](https://amazing.ahmadkailany.com/)
- [Python packaging](https://labex.io/pythoncheatsheet/es/cheatsheet/packaging)
- [Also python packaging](https://robot-educatif.info/es/python-packaging-pyproject/)

### AI Usage

AI assistance was used selectively throughout the development and final review phases for:

Supporting the understanding of the codebase, its logical structure, and the implementation of project requirements.
Assisting with debugging, identifying potential issues, analyzing edge cases, and suggesting possible solutions.
Drafting this README.md and standardizing PEP 257 docstrings across modules (reviewed and validated by the team).
