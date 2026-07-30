from typing import Optional
from pydantic import BaseModel

class CalculatorState(BaseModel):
    expression: str
    result: Optional[float] = None

