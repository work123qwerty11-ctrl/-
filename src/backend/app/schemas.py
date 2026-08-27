from pydantic import BaseModel, Field

class PlayRequest(BaseModel):
    user_id: int
    wager: float = Field(gt=0)

class MinesRequest(PlayRequest):
    mines: int = Field(default=3, ge=1, le=20)

class UpgradeRequest(PlayRequest):
    target_multiplier: float = Field(ge=1.1, le=100)

class CashoutRequest(BaseModel):
    user_id: int
    round_id: str
