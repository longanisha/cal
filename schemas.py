from pydantic import BaseModel
from datetime import datetime


class Expression(BaseModel):
    expr: str


class CalculatorLog(BaseModel):
    expr: str
    result: float
    timestamp: datetime

