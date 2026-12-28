from __future__ import annotations

import pytest

from app.domain.engine import DomainError, apply_action, compute_score, optimal_route
from app.domain.models import (
    AnswerQuestion,
    FinishInvestigation,
    GameSession,
    Phase,
    SessionStatus,
    VisitLocation,
)


def _complete_by_deadline(session: GameSession, scenario, visits: list[str]) -> None:
    """Посетить указанные локации, затем добить до дедлайна."""
    for loc in visits:
        apply_action(session, scenario, VisitLocation(location_id=loc))
    # добираем до конца 4-го дня
    fillers = ["docks", "southside", "graveyard"]
    i = 0
    while session.status == SessionStatus.IN_PROGRESS:
        apply_action(session, scenario, VisitLocation(location_id=fillers[i % len(fillers)]))
        i += 1


def test_answers_only_after_completion(session: GameSession, scenario):
    with pytest.raises(DomainError):
        apply_action(session, scenario, AnswerQuestion(question_id="q1", option_id="B"))


def test_answers_must_be_in_order(session: GameSession, scenario):
    apply_action(session, scenario, FinishInvestigation())
    with pytest.raises(DomainError):
        apply_action(session, scenario, AnswerQuestion(question_id="q2", option_id="B"))


def test_answer_cannot_be_changed(session: GameSession, scenario):
    apply_action(session, scenario, FinishInvestigation())
    apply_action(session, scenario, AnswerQuestion(question_id="q1", option_id="B"))
    with pytest.raises(DomainError):
        apply_action(session, scenario, AnswerQuestion(question_id="q1", option_id="A"))


def test_score_correct_answers_minus_penalty(session: GameSession, scenario):
    # посетим 5 платных адресов (лимит 4 → штраф 2)
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    apply_action(session, scenario, VisitLocation(location_id="library_orna"))
    apply_action(session, scenario, VisitLocation(location_id="arkham_advertiser"))
    apply_action(session, scenario, VisitLocation(location_id="miskatonic_university"))
    apply_action(session, scenario, VisitLocation(location_id="docks"))
    apply_action(session, scenario, FinishInvestigation())
    # отвечаем правильно на q1, q2, q3; неправильно на q4, q5
    apply_action(session, scenario, AnswerQuestion(question_id="q1", option_id="B"))  # +2
    apply_action(session, scenario, AnswerQuestion(question_id="q2", option_id="B"))  # +2
    apply_action(session, scenario, AnswerQuestion(question_id="q3", option_id="B"))  # +3
    apply_action(session, scenario, AnswerQuestion(question_id="q4", option_id="B"))  # 0
    apply_action(session, scenario, AnswerQuestion(question_id="q5", option_id="A"))  # 0
    # 7 − 2*(5−4) = 5
    assert session.score == 5


def test_score_no_penalty_within_limit(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    apply_action(session, scenario, VisitLocation(location_id="docks"))
    apply_action(session, scenario, FinishInvestigation())
    apply_action(session, scenario, AnswerQuestion(question_id="q1", option_id="B"))
    apply_action(session, scenario, AnswerQuestion(question_id="q2", option_id="B"))
    apply_action(session, scenario, AnswerQuestion(question_id="q3", option_id="B"))
    apply_action(session, scenario, AnswerQuestion(question_id="q4", option_id="A"))
    apply_action(session, scenario, AnswerQuestion(question_id="q5", option_id="C"))
    assert session.score == 12


def test_optimal_route_available_only_after_completion(session: GameSession, scenario):
    with pytest.raises(DomainError):
        optimal_route(session, scenario)
    apply_action(session, scenario, FinishInvestigation())
    route = optimal_route(session, scenario)
    assert route == scenario.optimal_route
