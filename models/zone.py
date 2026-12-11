from pydantic import BaseModel, Field
from enum import Enum

class ZoneType(Enum):
	NORMAL = "normal"
	BLOCKED = "blocked"
	RESTRICTED = "restricted"
	PRIORITY = "priority"

class Zone(BaseModel):
	name: str = Field(min_length=1, max_length=10)
	zone_type: ZoneType
	x: int
	y: int
