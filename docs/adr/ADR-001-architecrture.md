# ADR-001: Архитектура и стек

## Статус
Принято

## Контекст
Учебный проект: браузерная детективная игра на механике Mythos Tales.
Цели: TDD, микросервисы, оркестровка (k3s), CI/CD, polyglot.

## Решение
- Монорепо: pnpm workspaces + Turborepo.
- Сервисы:
  - gateway (NestJS) — JWT, маршрутизация.
  - auth-service (NestJS + Postgres) — аутентификация.
  - notes-service (NestJS + MongoDB) — Markdown-заметки (контент + пользовательские).
  - game-service (Python + FastAPI + Postgres) — машина состояний расследования.
  - directory-service (NestJS + MongoDB) — адресный справочник.
- Frontend: React + TS + Vite, React Query + Zustand.
- Оркестровка: Docker Compose (dev) → k3s (локально).
- CI/CD: GitHub Actions.
- Real-time: не используется в MVP (polling).

## Последствия
- Polyglot persistence: Postgres (auth, game) + MongoDB (notes, directory).
- Polyglot runtime: TS (NestJS) + Python (FastAPI).
- Больше инфраструктуры, но больше практики.
