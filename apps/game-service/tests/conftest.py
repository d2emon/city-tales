from __future__ import annotations

from uuid import uuid4

import pytest

from app.domain.models import GameSession, Phase
from app.domain.scenario import Deadline, LocationRule, QuestionRule, Scenario


@pytest.fixture
def scenario() -> Scenario:
    return Scenario(
        scenario_id="shadow-over-miskatonic",
        title="Тень над Мискатоником",
        deadline=Deadline(day=4, phase=Phase.EVENING),
        address_limit=4,
        penalty_per_extra_address=2,
        days=4,
        optimal_route=[
            "warren_house",
            "library_orna",
            "armitage_office",
            "arkham_advertiser",
            "miskatonic_university",
        ],
        locations={
            "library_orna": LocationRule(location_id="library_orna", special="opens_armitage_office"),
            "armitage_office": LocationRule(
                location_id="armitage_office",
                special="free_after_library",
                flag="diary_fragment",
            ),
            "warren_house": LocationRule(location_id="warren_house", flag="expedition_letter"),
            "miskatonic_university": LocationRule(
                location_id="miskatonic_university", flag="colleague_name"
            ),
            "arkham_advertiser": LocationRule(
                location_id="arkham_advertiser", flag="newspaper_clue"
            ),
            "docks": LocationRule(location_id="docks", flag="cargo_manifest"),
            "southside": LocationRule(location_id="southside", flag="witness_testimony"),
            "graveyard": LocationRule(location_id="graveyard", flag="strange_grave"),
        },
        questions=[
            QuestionRule(question_id="q1", correct_option="B", weight=2, order=1),
            QuestionRule(question_id="q2", correct_option="B", weight=2, order=2),
            QuestionRule(question_id="q3", correct_option="B", weight=3, order=3),
            QuestionRule(question_id="q4", correct_option="A", weight=2, order=4),
            QuestionRule(question_id="q5", correct_option="C", weight=3, order=5),
        ],
    )


@pytest.fixture
def session() -> GameSession:
    return GameSession(user_id=uuid4(), scenario_id="shadow-over-miskatonic")
