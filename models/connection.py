from models import Zone
from pydantic import BaseModel, Field, model_validator


class Connection(BaseModel):
    max_link_capacity: int = Field(default=1)
    path: tuple[str, str]
