"""Main entry point for the A-Maze-ing maze generator and visualizer.

This module handles command-line arguments, loads and validates the
configuration file, initializes the maze generator, and launches the
interactive menu.
"""

import sys
import mazegen

from parser import parser, reader
from pydantic import ValidationError
from menu import run_menu
from themes import COLORS


def main() -> None:

    """Run the maze generator application.

    Validates the command-line arguments, reads and parses the
    configuration file, and initializes the maze generator with
    the validated settings.

    Once initialized, launches the interactive menu.

    Handles configuration errors, file access issues, unexpected
    input errors, and keyboard interruptions.
    """

    if len(sys.argv) != 2:
        print(COLORS.crimson.value,
              "Usage: python3 a_maze_ing.py config.txt",
              COLORS.reset.value)
        sys.exit()

    try:
        config = reader(sys.argv[1])
        valid_dict = parser(config)

    except ValidationError as e:
        print(COLORS.crimson.value,
              e.errors()[0]["msg"],
              COLORS.reset.value)
        sys.exit()

    except FileNotFoundError:
        print(COLORS.crimson.value,
              f"Error: Configuration file '{sys.argv[1]}' not found",
              COLORS.reset.value)
        sys.exit()

    except PermissionError:
        print(COLORS.crimson.value,
              f"Error: Cannot read '{sys.argv[1]}'",
              COLORS.reset.value)
        sys.exit()

    except (ValueError, KeyError, IndexError) as e:
        print(COLORS.crimson.value,
              "Error: ", e,
              COLORS.reset.value)
        sys.exit()

    width = valid_dict.width
    height = valid_dict.height

    entry = valid_dict.entry
    exit_pos = valid_dict.exit_pos
    perfect = valid_dict.perfect

    output_file = valid_dict.output_file

    seed = valid_dict.seed

    maze_gen = mazegen.MazeGenerator(width,
                                     height,
                                     entry,
                                     exit_pos,
                                     perfect,
                                     output_file,
                                     seed)

    try:
        run_menu(maze_gen)
    except KeyboardInterrupt:
        print(COLORS.crimson.value, "\nKeyboardInterrupt", COLORS.reset.value)
        sys.exit()
    except Exception:
        print(COLORS.crimson.value, "\nUnexpected Error, exiting program...",
              COLORS.reset.value)
        sys.exit()


if __name__ == "__main__":

    main()
