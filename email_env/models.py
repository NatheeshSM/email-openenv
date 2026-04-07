from pydantic import BaseModel
from typing import Optional

class EmailState(BaseModel):
    email_text: str
    sender_type: str
    priority: str
    detected_intent: Optional[str] = None
    time_elapsed: float = 0.0
    done: bool = False

class Action(BaseModel):
    type: str