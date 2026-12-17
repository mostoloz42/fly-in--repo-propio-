#custom_exception sera la clase padre de todas las excepciones custom, que tendra un metodo de print error (con colores o algo) que heredaran las hijas
from abc import abstractmethod

class CustomException(Exception):
    msg: str
    line: str

    def __init__(self, msg: str) -> None:
        self.msg = msg

    @abstractmethod
    def log_error(error: str) -> None:
        pass
