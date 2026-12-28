from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Phase(StrEnum):
    MORNING = "morning"
    DAY = "day"
    EVENING = "evening"


class SessionStatus(StrEnum):
    IN_PROGRESS = "in_progress"
    COMPLETED_BY_PLAYER = "completed_by_player"
    COMPLETED_BY_DEADLINE = "completed_by_deadline"


class Visit(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    location_id: str
    day: int
    phase: Phase
    is_free: bool = False
    is_repeat: bool = False
    note_id: UUID | None = None


class Answer(BaseModel):
    question_id: str
    option_id: str
    is_correct: bool
    weight: int


class GameSession(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID
    scenario_id: str
    status: SessionStatus = SessionStatus.IN_PROGRESS
    current_day: int = 1
    current_phase: Phase = Phase.MORNING
    visits: list[Visit] = Field(default_factory=list)
    flags: set[str] = Field(default_factory=set)
    answers: list[Answer] = Field(default_factory=list)
    score: int | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: datetime | None = None


# --- Actions (discriminated union) ---

class VisitLocation(BaseModel):
    type: Literal["visit"] = "visit"
    location_id: str


class VisitFreeLocation(BaseModel):
    type: Literal["visit_free"] = "visit_free"
    location_id: str


class FinishInvestigation(BaseModel):
    type: Literal["finish"] = "finish"


class AnswerQuestion(BaseModel):
    type: Literal["answer"] = "answer"
    question_id: str
    option_id: str


Action = VisitLocation | VisitFreeLocation | FinishInvestigation | AnswerQuestion
