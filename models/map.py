from models import Zone
from models import Drone
from models import Connection
from pydantic import BaseModel, Field


class Map(BaseModel):
    zone_list: list[Zone]
    drone_list: list[Drone]
    conn_list: list[Connection]
    start_hub: Zone
    goal_hub: Zone

    def __init__(self):
        pass