class Color():
    color: str
    reset: str
    color_dict: dict[str, str]

    color_dict = {
            "red": "\033[38;2;217;81;56m", "darkred": "\033[38;2;163;0;0m",
            "maroon": "\033[38;2;85;0;0m", "crimson": "\033[38;2;153;28;0m",
            "orange": "\033[38;2;247;154;40m", "gold": "\033[38;2;255;191;0m",
            "yellow": "\033[38;2;255;225;84m", "green": "\033[38;2;0;143;5m",
            "cyan": "\033[38;2;27;228;198m", "blue": "\033[38;2;79;90;201m",
            "purple": "\033[38;2;86;0;176m",
            "violet": "\033[38;2;196;136;242m",
            "pink": "\033[38;2;243;148;255m", "black": "\033[38;2;0;0;0m",
            "white": "\033[38;2;255;255;255m", "brown": "\033[38;2;130;71;0m",
            "gray": "\033[38;2;128;128;128m", "rainbow": "rainbow"
    }
    reset = "\033[0m"

    @staticmethod
    def translate_to_ansi(color: str) -> str:
        if (color.lower() not in Color.color_dict.keys()):
            print("Unknown color, using default color")
            return (Color.reset)
        else:
            return (Color.color_dict[color.lower()])

    @staticmethod
    def print_rainbow(log_msg: str) -> None:
        color_list: list[str] = list(Color.color_dict.values())
        c_index: int = 0
        for i in log_msg:
            print(f"{color_list[c_index]}{i}", end="")
            c_index += 1
            if (c_index >= len(color_list) - 1):
                c_index = 0
        print(Color.reset + "\n")

    def __init__(self, c: str) -> None:
        self.color = self.translate_to_ansi(c)
        if self.color == "rainbow":
            Color.print_rainbow(f"Asi se verá el {c}")
        else:
            print(f"{self.color}Asi se verá el {c}{self.reset}")
