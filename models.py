from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List


class Expression(SQLModel):
    expr: str


class Session(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    started_at: datetime
    ended_at: Optional[datetime] = None
    
    # Relationship: 1-to-many with CalculatorLog (with cascade delete)
    logs: List["CalculatorLog"] = Relationship(
        back_populates="session",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )


class CalculatorLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    expr: str
    result: float
    timestamp: datetime
    session_id: Optional[int] = Field(default=None, foreign_key="session.id")
    
    # Relationship: many-to-one with Session
    session: Optional[Session] = Relationship(back_populates="logs")

