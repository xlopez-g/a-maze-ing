from enum import Enum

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


class Themes (Enum):
    default = {"background": COLORS.grey,
               "wall_color": COLORS.white,
               "entry_point": COLORS.green,
               "exit_point": COLORS.red,
               "forty_two_center": COLORS.grey,
               "around_forty_two": COLORS.black,
               "solution": COLORS.cyan}

    forest = {
        "background": COLORS.forest_green,
        "wall_color": COLORS.chocolate,
        "entry_point": COLORS.mint,
        "exit_point": COLORS.coral,
        "forty_two_center": COLORS.olive,
        "around_forty_two": COLORS.emerald,
        "solution": COLORS.gold
    }

    cyberpunk = {
        "background": COLORS.charcoal,
        "wall_color": COLORS.purple,
        "entry_point": COLORS.lime,
        "exit_point": COLORS.pink,
        "forty_two_center": COLORS.darkpurple,
        "around_forty_two": COLORS.crimson,
        "solution": COLORS.turquoise
    }

    arctic = {
        "background": COLORS.navy,
        "wall_color": COLORS.iceblue,
        "entry_point": COLORS.gold,
        "exit_point": COLORS.coral,
        "forty_two_center": COLORS.skyblue,
        "around_forty_two": COLORS.teal,
        "solution": COLORS.mint
    }

    monochrome = {
        "background": COLORS.black,
        "wall_color": COLORS.lightgrey,
        "entry_point": COLORS.white,
        "exit_point": COLORS.orange,
        "forty_two_center": COLORS.darkgrey,
        "around_forty_two": COLORS.grey,
        "solution": COLORS.turquoise
    }

    toxic = {
        "background": COLORS.charcoal,
        "wall_color": COLORS.forest_green,
        "entry_point": COLORS.yellow,
        "exit_point": COLORS.pink,
        "forty_two_center": COLORS.olive,
        "around_forty_two": COLORS.emerald,
        "solution": COLORS.lime
    }
