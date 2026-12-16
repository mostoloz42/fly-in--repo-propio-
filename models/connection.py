from pydantic import BaseModel, Field


class Connection(BaseModel):
    max_link_capacity: int = Field(default=1)
    path: tuple[str, str]
