from __future__ import annotations

import pytest

from app.domain.engine import DomainError, apply_action
from app.domain.models import GameSession, SessionStatus, VisitFreeLocation, VisitLocation


def test_visit_marks_location_and_flag(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    assert session.visits[0].location_id == "warren_house"
    assert "expedition_letter" in session.flags


def test_repeat_visit_allowed_and_marked(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    apply_action(session, scenario, VisitLocation(location_id="warren_house"))
    assert session.visits[1].is_repeat is True
    assert session.visits[1].location_id == "warren_house"


def test_free_visit_requires_library_same_phase(session: GameSession, scenario):
    # без библиотеки — ошибка
    with pytest.raises(DomainError):
        apply_action(session, scenario, VisitFreeLocation(location_id="armitage_office"))
    # после библиотеки — ок
    apply_action(session, scenario, VisitLocation(location_id="library_orna"))
    apply_action(session, scenario, VisitFreeLocation(location_id="armitage_office"))
    assert session.visits[-1].is_free is True
    assert "diary_fragment" in session.flags


def test_free_visit_does_not_advance_phase(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="library_orna"))
    phase_after_library = session.current_phase
    apply_action(session, scenario, VisitFreeLocation(location_id="armitage_office"))
    assert session.current_phase == phase_after_library


def test_free_visit_not_counted_in_limit(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="library_orna"))
    apply_action(session, scenario, VisitFreeLocation(location_id="armitage_office"))
    paid = sum(1 for v in session.visits if not v.is_free)
    assert paid == 1


def test_free_visit_rejects_non_special_location(session: GameSession, scenario):
    apply_action(session, scenario, VisitLocation(location_id="library_orna"))
    with pytest.raises(DomainError):
        apply_action(session, scenario, VisitFreeLocation(location_id="warren_house"))
