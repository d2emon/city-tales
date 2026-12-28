from __future__ import annotations

from datetime import datetime

from app.domain.models import (
    Action,
    Answer,
    AnswerQuestion,
    FinishInvestigation,
    GameSession,
    Phase,
    SessionStatus,
    Visit,
    VisitFreeLocation,
    VisitLocation,
)
from app.domain.scenario import Scenario

PHASE_ORDER: list[Phase] = [Phase.MORNING, Phase.DAY, Phase.EVENING]


class DomainError(Exception):
    """Нарушение правил игры."""


def _next_phase(phase: Phase) -> tuple[Phase, bool]:
    """Вернуть следующую фазу и флаг 'новый день'."""
    idx = PHASE_ORDER.index(phase)
    if idx + 1 < len(PHASE_ORDER):
        return PHASE_ORDER[idx + 1], False
    return Phase.MORNING, True


def _is_deadline_reached(session: GameSession, scenario: Scenario) -> bool:
    return (
        session.current_day > scenario.deadline.day
        or (
            session.current_day == scenario.deadline.day
            and session.current_phase == scenario.deadline.phase
            and session.status == SessionStatus.IN_PROGRESS
            and _phase_used(session, session.current_day, session.current_phase)
        )
    )


def _phase_used(session: GameSession, day: int, phase: Phase) -> bool:
    return any(
        v.day == day and v.phase == phase and not v.is_free for v in session.visits
    )


def _advance_phase(session: GameSession, scenario: Scenario) -> None:
    next_phase, new_day = _next_phase(session.current_phase)
    if new_day:
        session.current_day += 1
    session.current_phase = next_phase
    if session.current_day > scenario.deadline.day:
        session.status = SessionStatus.COMPLETED_BY_DEADLINE
        session.completed_at = datetime.utcnow()
    elif (
        session.current_day == scenario.deadline.day
        and session.current_phase == scenario.deadline.phase
        and _phase_used(session, session.current_day, session.current_phase)
    ):
        session.status = SessionStatus.COMPLETED_BY_DEADLINE
        session.completed_at = datetime.utcnow()


def _ensure_in_progress(session: GameSession) -> None:
    if session.status != SessionStatus.IN_PROGRESS:
        raise DomainError("session is not in progress")


def _apply_visit(session: GameSession, scenario: Scenario, location_id: str) -> None:
    rule = scenario.locations.get(location_id)
    if rule is None:
        raise DomainError(f"unknown location: {location_id}")
    if _phase_used(session, session.current_day, session.current_phase):
        raise DomainError("phase already used")
    is_repeat = any(v.location_id == location_id for v in session.visits)
    visit = Visit(
        location_id=location_id,
        day=session.current_day,
        phase=session.current_phase,
        is_free=False,
        is_repeat=is_repeat,
    )
    session.visits.append(visit)
    if rule.flag:
        session.flags.add(rule.flag)
    _advance_phase(session, scenario)


def _apply_free_visit(session: GameSession, scenario: Scenario, location_id: str) -> None:
    rule = scenario.locations.get(location_id)
    if rule is None:
        raise DomainError(f"unknown location: {location_id}")
    if rule.special != "free_after_library":
        raise DomainError(f"location {location_id} cannot be visited for free")
    # требуется, чтобы в эту же фазу была посещена library_orna
    has_library_this_phase = any(
        v.location_id == "library_orna"
        and v.day == session.current_day
        and v.phase == session.current_phase
        and not v.is_free
        for v in session.visits
    )
    if not has_library_this_phase:
        raise DomainError("free visit requires library_orna in the same phase")
    is_repeat = any(v.location_id == location_id for v in session.visits)
    visit = Visit(
        location_id=location_id,
        day=session.current_day,
        phase=session.current_phase,
        is_free=True,
        is_repeat=is_repeat,
    )
    session.visits.append(visit)
    if rule.flag:
        session.flags.add(rule.flag)
    # фазу не двигаем


def apply_action(session: GameSession, scenario: Scenario, action: Action) -> GameSession:
    if isinstance(action, VisitLocation):
        _ensure_in_progress(session)
        _apply_visit(session, scenario, action.location_id)
    elif isinstance(action, VisitFreeLocation):
        _ensure_in_progress(session)
        _apply_free_visit(session, scenario, action.location_id)
    elif isinstance(action, FinishInvestigation):
        _ensure_in_progress(session)
        session.status = SessionStatus.COMPLETED_BY_PLAYER
        session.completed_at = datetime.utcnow()
    elif isinstance(action, AnswerQuestion):
        _apply_answer(session, scenario, action)
    else:
        raise DomainError(f"unknown action: {action!r}")
    return session


def _apply_answer(session: GameSession, scenario: Scenario, action: AnswerQuestion) -> None:
    if session.status == SessionStatus.IN_PROGRESS:
        raise DomainError("cannot answer while investigation is in progress")
    ordered = scenario.ordered_questions()
    if len(session.answers) >= len(ordered):
        raise DomainError("all questions already answered")
    expected = ordered[len(session.answers)]
    if expected.question_id != action.question_id:
        raise DomainError(f"expected question {expected.question_id}, got {action.question_id}")
    if action.option_id not in {o for o in ["A", "B", "C", "D"]}:
        raise DomainError(f"unknown option: {action.option_id}")
    is_correct = action.option_id == expected.correct_option
    session.answers.append(
        Answer(
            question_id=action.question_id,
            option_id=action.option_id,
            is_correct=is_correct,
            weight=expected.weight if is_correct else 0,
        )
    )
    if len(session.answers) == len(ordered):
        session.score = compute_score(session, scenario)


def compute_score(session: GameSession, scenario: Scenario) -> int:
    correct_points = sum(a.weight for a in session.answers if a.is_correct)
    paid_visits = sum(1 for v in session.visits if not v.is_free)
    penalty = scenario.penalty_per_extra_address * max(0, paid_visits - scenario.address_limit)
    return correct_points - penalty


def optimal_route(session: GameSession, scenario: Scenario) -> list[str]:
    if session.status == SessionStatus.IN_PROGRESS:
        raise DomainError("optimal route is available only after completion")
    return list(scenario.optimal_route)
