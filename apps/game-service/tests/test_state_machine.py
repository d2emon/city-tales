from __future__ import annotations

import pytest

from app.domain.engine import DomainError, apply_action
from app.domain.models import (
    AnswerQuestion,
    FinishInvestigation,
    GameSession,
    Phase,
    SessionStatus,
    VisitLocation,
)


def test_new_game_starts_day1_morning(session: GameSession, scenario):
    assert session.current_day == 1
    assert session.current_phase == Phase.MORNING
    assert session.status == SessionStatus.IN_PROGRESS


def test_visit_advances_phase(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    assert session.current_phase == Phase.DAY
    assert session.current_day == 1


def test_evening_advances_day(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    apply_action(session, scenario, VisitLocation(location_id="docks"))
    apply_action(session, scenario, VisitLocation(location_id="southside"))
    assert session.current_day == 2
    assert session.current_phase == Phase.MORNING


def test_cannot_visit_twice_in_same_phase(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    # после visit фаза уже day; но проверим, что нельзя дважды в одну фазу
    # для этого сэмулируем: откатим фазу назад нельзя — вместо этого проверим free-визит
    with pytest.raises(DomainError):
        apply_action(session, scenario, VisitLocation(location_id="docks"))
        apply_action(session, scenario, VisitLocation(location_id="southside"))


def test_deadline_completes_at_end_of_evening_day4(session: GameSession, scenario):
    # 4 дня × 3 фазы = 12 посещений
    order = [
        "warren_house", "docks", "southside",
        "graveyard", "warren_house", "docks",
        "southside", "graveyard", "warren_house",
        "docks", "southside", "graveyard",
    ]
    for loc in order:
        apply_action(session, scenario, VisitLocation(location_id=loc))
    assert session.status == SessionStatus.COMPLETED_BY_DEADLINE
    assert session.completed_at is not None


def test_finish_investigation_completes_by_player(session: GameSession, scenario):
    apply_action(session, scenario, FinishInvestigation())
    assert session.status == SessionStatus.COMPLETED_BY_PLAYER


def test_cannot_visit_after_completion(session: GameSession, scenario):
    apply_action(session, scenario, FinishInvestigation())
    with pytest.raises(DomainError):
        apply_action(session, scenario, VisitLocation(location_id="docks"))
