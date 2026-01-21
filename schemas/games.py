from pydantic import BaseModel, Field, ConfigDict


class SGameBase(BaseModel):
    title: str
    platform: str | None
    genre: str | None
    hours: int = Field(ge=0)
    is_finished: bool = False
    rating: int | None = Field(ge=1, le=10)


class SGameAdd(SGameBase):
    pass


class SGame(SGameBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class SGameRate(BaseModel):
    rating: int = Field(ge=1, le=10)
