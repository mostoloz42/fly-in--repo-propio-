from pydantic import BaseModel, Field, model_validator
from models import Color
from enum import Enum

class ZoneType(Enum):
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"

class Zone(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    zone_type: ZoneType = Field(default="normal")
    max_drones: int = Field(default=1, ge=0)
    color: str = Field(default=Color.reset)
    priority: int = Field(default=1)
    x: int
    y: int

    @model_validator(mode="after")
    def validate_data(self) -> "Zone":
        if (self.zone_type == ZoneType.BLOCKED):
            self.max_drones = 0
