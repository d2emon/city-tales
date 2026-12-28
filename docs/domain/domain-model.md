# Доменная модель

## game-service (Pydantic)

### Перечисления
- Phase: morning | day | evening
- SessionStatus: in_progress | completed_by_player | completed_by_deadline

### GameSession
- id: UUID
- user_id: UUID
- scenario_id: str
- status: SessionStatus
- current_day: int
- current_phase: Phase
- visits: list[Visit]
- flags: set[str]
- answers: list[Answer]
- score: int | None
- created_at: datetime
- completed_at: datetime | None

### Visit
- id: UUID
- location_id: str
- day: int
- phase: Phase
- is_free: bool
- is_repeat: bool
- note_id: UUID | None

### Answer
- question_id: str
- option_id: str
- is_correct: bool
- weight: int

### Действия (discriminated union)
- VisitLocation(location_id) — обычное посещение
- VisitFreeLocation(location_id) — бесплатное (только armitage_office после library_orna)
- FinishInvestigation() — завершить досрочно
- AnswerQuestion(question_id, option_id) — ответ (только после завершения, строго по порядку)

## notes-service (MongoDB)
Note {
  _id, type: intro|newspaper|location|question|user_note,
  scenario_id?, owner_id? ("system" или user_id),
  title, body_markdown, metadata: {...},
  created_at, updated_at
}

## directory-service (MongoDB)
DirectoryEntry {
  _id, scenario_id, title, summary, location_id,
  search_keys: [string], organization: string|null
}
