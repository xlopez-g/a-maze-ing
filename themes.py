from models import COLORS
from enum import Enum

class Themes (Enum) :
    default = {"background":COLORS.grey,
               "wall_color":COLORS.white,
               "entry_point":COLORS.green,
               "exit_point":COLORS.red,
               "forty_two_center":COLORS.grey,
               "around_forty_two":COLORS.black,
               "solution":COLORS.cyan}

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

    sakura = {
        "background": COLORS.darkpurple,
        "wall_color": COLORS.pink,
        "entry_point": COLORS.mint,
        "exit_point": COLORS.gold,
        "forty_two_center": COLORS.lavender,
        "around_forty_two": COLORS.white,
        "solution": COLORS.coral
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