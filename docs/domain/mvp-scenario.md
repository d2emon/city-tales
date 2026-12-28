# Сценарий MVP: «Тень над Мискатоником»

## Параметры
- scenario_id: shadow-over-miskatonic
- deadline: { day: 4, phase: evening }
- address_limit: 4
- penalty_per_extra_address: 2
- days: 4
- phases_per_day: [morning, day, evening]
- optimal_route: [warren_house, library_orna, armitage_office, arkham_advertiser, miskatonic_university]

## Вводная
(текст — см. notes-service, тип intro)

## Газеты
(2 выпуска — см. notes-service, тип newspaper)

## Локации (8)
| ID | Название | Особое |
|---|---|---|
| library_orna | Библиотека Орна | Открывает бесплатный визит в armitage_office |
| armitage_office | Кабинет Армитеджа | Бесплатный (после library_orna) |
| warren_house | Дом Уорренов | — |
| miskatonic_university | Университет Мискатоник | — |
| arkham_advertiser | Редакция «Аркхем Адвертайзер» | — |
| docks | Доки | — |
| southside | Саутсайд | — |
| graveyard | Кладбище | — |

## Справочник (8 записей)
| ID | Запись | search_keys | location_id |
|---|---|---|---|
| dir_warren | Уоррен, Элайджа | [Уоррен, Элайджа, профессор, вдова] | warren_house |
| dir_armitage | Армитедж, Генри | [Армитедж, Генри, доктор, библиотекарь] | library_orna |
| dir_advertiser | Аркхем Адвертайзер | [Аркхем Адвертайзер, газета, редакция] | arkham_advertiser |
| dir_university | Университет Мискатоник | [Университет, Мискатоник, кафедра, археология] | miskatonic_university |
| dir_docks | Портовое управление | [Доки, порт, груз, управление] | docks |
| dir_southside | Саутсайд | [Саутсайд, трущобы, квартал] | southside |
| dir_graveyard | Старое кладбище | [Кладбище, могила, старое] | graveyard |
| dir_library | Библиотека Орна | [Библиотека, Орн, Орна, кабинет] | library_orna |

## Вопросы (5)
| ID | Вопрос | Варианты | Правильный | Вес |
|---|---|---|---|---|
| q1 | Кто обратился к детективу? | A) Шериф; B) Вдова профессора Уоррена; C) Доктор Армитедж; D) Редактор газеты | B | 2 |
| q2 | Где работал профессор Уоррен? | A) В университете Мискатоник; B) В библиотеке Орна; C) В редакции газеты; D) В доках | B | 2 |
| q3 | Что нашли в кабинете Армитеджа? | A) Карту; B) Фрагмент дневника; C) Письмо; D) Ключ | B | 3 |
| q4 | Кто был коллегой профессора? | A) Доктор Генри Армитедж; B) Шериф; C) Вдова; D) Редактор | A | 2 |
| q5 | Где видели странные огни? | A) В доках; B) На кладбище; C) Над долиной Мискатоника; D) В университете | C | 3 |

Максимум: 12 баллов.

## Формула счёта
paid_visits = число посещений, где is_free == false (включая повторные)
score = Σ weight(правильные ответы) − 2 × max(0, paid_visits − 4)
