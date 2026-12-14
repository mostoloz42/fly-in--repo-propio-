from models import Zone
from models import Drone
from models import Connection
from pydantic import BaseModel, Field


class Map(BaseModel):
	zone_list: list[Zone]
	drone_list: list[Drone]
	conn_list: list[Connection]

	def __init__(self):
		self.zone_list = []
		self.drone_list = []
		self.conn_list = []