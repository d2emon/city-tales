from __future__ import annotations

from pydantic import BaseModel

from app.domain.models import Phase


class Deadline(BaseModel):
    day: int
    phase: Phase


class LocationRule(BaseModel):
    location_id: str
    flag: str | None = None
    special: str | None = None


class QuestionRule(BaseModel):
    question_id: str
    correct_option: str
    weight: int
    order: int


class Scenario(BaseModel):
    scenario_id: str
    title: str
    deadline: Deadline
    address_limit: int
    penalty_per_extra_address: int
    days: int
    optimal_route: list[str]
    locations: dict[str, LocationRule]
    questions: list[QuestionRule]

    def question_by_id(self, qid: str) -> QuestionRule:
        for q in self.questions:
            if q.question_id == qid:
                return q
        raise KeyError(qid)

    def ordered_questions(self) -> list[QuestionRule]:
        return sorted(self.questions, key=lambda q: q.order)
