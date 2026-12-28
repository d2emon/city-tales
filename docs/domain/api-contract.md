# API-контракт (набросок)

## auth-service
POST /auth/register {email, password}
POST /auth/login {email, password} → {access_token}
GET  /auth/me → {id, email, roles}

## notes-service
GET  /notes?type=&scenario_id=&q=
GET  /notes/{id}
POST /notes {type, title, body_markdown, metadata}
PATCH /notes/{id}
DELETE /notes/{id}

## directory-service
GET /directory?scenario_id=&q=
GET /directory/{id}

## game-service
POST /games {scenario_id} → GameSession
GET  /games/{id} → GameSession
POST /games/{id}/actions {type, ...} → GameSession
GET  /games/{id}/legal-actions → list[Action]

## gateway
Проксирует /auth/*, /notes/*, /directory/*, /games/* с JWT-валидацией.
