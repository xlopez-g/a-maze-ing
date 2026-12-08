from themes import Themes
from themes import COLORS
from printer import printer
from mazegen.create_printable_mazes import create_hex_maze
import mazegen


def regenerate_maze(
        maze_gen: mazegen.MazeGenerator) -> mazegen.MazeGenerator:
    """Generate a new random maze keeping the same configuration parameters.

    Args:
        maze_gen: Existing ``MazeGenerator`` instance to copy settings from.

    Returns:
        mazegen.MazeGenerator: New generator instance with ``seed=None``.
    """
    new_mazegen = mazegen.MazeGenerator(maze_gen.width,
                                        maze_gen.height,
                                        maze_gen.entry,
                                        maze_gen.exit_pos,
                                        maze_gen.perfect,
                                        maze_gen.output_file,
                                        None)
    return new_mazegen


def display_menu() -> str:
    """Display interactive options and prompt the user for a choice.

    Returns:
        str: Raw user input string.
    """

    print("1 - Generate another maze")
    print("2 - Show/Hide solution")
    print("3 - Change maze theme")
    print("4 - Exit")
    choice = input("Enter your choice 1 - 4: ")
    return choice


def run_menu(maze_gen: mazegen.MazeGenerator) -> None:
    """Run the interactive terminal loop to display and control the maze.

    Args:
        maze_gen: Initialized ``MazeGenerator`` instance to render.
    """
    show_solution = False
    hex_maze = create_hex_maze(maze_gen.maze)
    colors = list(Themes)
    index = 0
    theme = colors[index]
    show_solution = False
    animate = False

    while True:
        printer(hex_maze,
                maze_gen.entry,
                maze_gen.exit_pos,
                maze_gen.final_path,
                theme,
                show_solution,
                animate)
        choice = display_menu()
        match choice.strip():
            case "1":
                print("\033c", end="", flush=True)
                maze_gen = regenerate_maze(maze_gen)
                hex_maze = create_hex_maze(maze_gen.maze)
                animate = True
            case "2":
                animate = False
                print("\033c", end="", flush=True)
                show_solution = not show_solution
            case "3":
                animate = False
                print("\033c", end="", flush=True)
                index += 1
                if index > len(colors) - 1:
                    index = 0
                theme = colors[index]
            case "4":
                break
            case _:
                animate = False
                print("\033c", end="", flush=True)
                print(COLORS.crimson.value, "Invalid input\n",
                      COLORS.reset.value)
