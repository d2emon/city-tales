# Тест-кейсы (TDD, red-фаза)

## game-service (pytest)
### Машина состояний
- test_new_game_starts_day1_morning
- test_visit_advances_phase
- test_evening_advances_day
- test_deadline_completes_session_at_end_of_evening_day4
- test_finish_investigation_completes_by_player
- test_cannot_visit_after_completion

### Посещения
- test_visit_marks_location_visited
- test_repeat_visit_allowed_and_marks_is_repeat
- test_repeat_visit_counts_toward_limit
- test_free_visit_armitage_only_after_library_same_phase
- test_free_visit_not_counted_in_limit
- test_free_visit_does_not_advance_phase

### Ответы и счёт
- test_answers_only_after_completion
- test_answers_must_be_in_order
- test_answer_cannot_be_changed
- test_score_correct_answers_minus_penalty
- test_score_no_penalty_within_limit
- test_optimal_route_returned_after_completion

## notes-service (Jest)
- test_create_user_note_with_visit_id
- test_system_notes_readonly_for_users
- test_markdown_sanitization
- test_filter_by_type_and_scenario

## directory-service (Jest)
- test_search_by_surname
- test_search_by_organization
- test_search_case_insensitive
- test_entry_links_to_location

## auth-service (Jest)
- test_register_login_jwt
- test_roles_enforced

## E2E (Playwright)
- test_full_scenario_flow
