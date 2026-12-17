# parsing error heredara de custom_exception y tendra varias clases hijas que sean rollo parse_hub_error, parse_conn_error...
from abc import abstractmethod
from .custom_exception import CustomException

class ParsingError(CustomException):
    msg: str

    def __init__(self, msg: str) -> None:
        super().__init__(f"Parsing Error: [{msg}]")


    def log_error(self) -> None:
        print(f"\033[38;2;255;0;0m{self.msg}\033[0m")
