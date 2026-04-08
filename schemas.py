from pydantic import BaseModel
from typing import Dict, Any

class Observation(BaseModel):
    task: str
    input: Dict[str, Any]

class Action(BaseModel):
    output: str

class Reward(BaseModel):
    score: float