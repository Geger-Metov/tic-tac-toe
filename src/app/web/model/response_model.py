from typing import List
from uuid import UUID

from pydantic import BaseModel, Field


class BoardResponse(BaseModel):
    grid: List[List[int]]


class GameResponse(BaseModel):
    game_id: UUID = Field(..., alias="id")  # Serialized as "id" in JSON
    board: BoardResponse

    model_config = {
        "validate_by_name": True,  # equivalent of allow_population_by_field_name
        "populate_by_name": True,  # allows passing "game_id" when constructing the model
    }
