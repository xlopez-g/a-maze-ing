from models import COLORS
from themes import Themes
from printer import printer
from create_printable_mazes import create_hex_maze
import MazeGenerator as mzg

def regenerate_maze(
        maze_gen: mzg.MazeGenerator) -> mzg.MazeGenerator:
    new_mazegen = mzg.MazeGenerator(maze_gen.width,
                                    maze_gen.height,
                                    maze_gen.entry,
                                    maze_gen.exit_pos,
                                    maze_gen.perfect,
                                    maze_gen.output_file,
                                    None)
    return new_mazegen


def display_menu() -> str:
    try:
        print("1 - Generate another maze")
        print("2 - Show/Hide solution")
        print("3 - Change maze colours")
        print("4 - Exit")
        choice = input("Enter your choice 1 - 4: ")
        return choice
    except KeyboardInterrupt:
        print(COLORS.crimson.value, "\nKeyboardInterrupt", COLORS.reset.value)
        return "4"
    except Exception as e:
        print(COLORS.crimson.value, "\n", e, COLORS.reset.value)
        return "4"


def run_menu( maze_gen: mzg.MazeGenerator) -> None:
    show_solution = False
    hex_maze = create_hex_maze(maze_gen.maze)
    colors = list(Themes)
    index = 0
    theme = colors[index]
    while True:
        printer(hex_maze,
                    maze_gen.entry,
                    maze_gen.exit_pos,
                    maze_gen.final_path,
                    theme,
                    show_solution)
        choice = display_menu()
        match choice.strip():
            case "1":
                print("\033c", end="", flush=True)
                maze_gen = regenerate_maze(maze_gen)
                hex_maze = create_hex_maze(maze_gen.maze)
            case "2":
                print("\033c", end="", flush=True)
                show_solution = not show_solution
            case "3":
                print("\033c", end="", flush=True)
                index += 1
                if index > len(colors) - 1:
                    index = 0
                theme= colors[index]
            case "4":
                break
            case _:
                print(COLORS.crimson.value, "invalid option",
                      COLORS.reset.value)
                print("\033c", end="", flush=True)
                
