from pydantic import BaseModel, Field
from models import Zone, Connection


class Drone():
    id: int
    curr_location: Zone | Connection

    def __init__(self, id: int, start: Zone) -> None:
        self.id = id
        self.curr_location = start
