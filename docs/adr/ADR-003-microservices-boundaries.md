# ADR-003: Границы микросервисов

## Статус
Принято

## Решение
| Сервис | Хранит | Не хранит |
|---|---|---|
| auth-service | пользователей, хэши паролей, роли | — |
| notes-service | Markdown-заметки (intro, newspaper, location, question, user_note) | состояние игры |
| game-service | сессии, посещения, ответы, счёт | контент, справочник |
| directory-service | записи справочника (location_id, search_keys, summary) | описания локаций |
| gateway | — | — |

## Взаимодействие
- Frontend → Gateway → сервисы (REST).
- game-service хранит `note_id` для пользовательских заметок (ссылка на notes-service).
- directory-service хранит `location_id`; описание локации — в notes-service.
- Сервисы не ходят друг к другу напрямую в MVP (кроме gateway-агрегации).
