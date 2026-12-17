from abc import abstractmethod
from .custom_exception import CustomException

class ValidationError(CustomException):
    msg: str

    def __init__(self, msg: str) -> None:
        super().__init__(f"validation error: {msg}")


    def log_error(self) -> None:
        print(f"\033[38;2;217;81;56m{self.msg}\033[0m")
