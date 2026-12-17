from models import Zone
from models import Drone
from models import Connection
import sys


class Map():
    zone_list: list[Zone]
    drone_list: list[Drone]
    conn_list: list[Connection]
    start_hub: Zone
    goal_hub: Zone
    use_colors: bool = sys.stdout.isatty()

    def __init__(self):
        self.zone_list = []
        self.drone_list = []
        self.conn_list = []
