from pydantic import BaseModel, Field
from models import Zone, Connection


class Drone(BaseModel):
    id: int
    curr_location: Zone | Connection

    def log_info(self) -> None:
        print(f"D{self.id}")
