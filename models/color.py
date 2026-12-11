class Color():
    color: str
    reset: str

    reset = "\033[0m"

    @staticmethod
    def	translate_to_ansi(color: str) -> str:
        colors: dict[str, str]

        colors = {"red": "\033[38;2;217;81;56m", "orange": "\033[38;2;247;154;40m",
              "yellow": "\033[38;2;255;225;84m", "green": "\033[38;2;0;143;5m",
              "cyan": "\033[38;2;27;228;198m", "blue": "\033[38;2;79;90;201m",
              "purple": "\033[38;2;217;81;56m", "pink": "\033[38;2;217;81;56m",
              "black": "\033[38;2;217;81;56m", "white": "\033[38;2;217;81;56m",
              "brown": "\033[38;2;217;81;56m", "gray": "\033[38;2;217;81;56m"
        }
        if (color.lower() not in colors.keys()):
            print("Unknown color, using default color")
            return ("")
        else:
            return colors[color.lower()]

    def __init__(self, c: str) -> None:
        self.color = self.translate_to_ansi(c)


