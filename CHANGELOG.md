# Changelog

## [0.1.1] - 2026-12-04

### Fixed

- `agoralar-ui path` — документированная команда теперь принимается (раньше
  работал только вызов без аргументов, а `$(agoralar-ui path)` печатал ошибку).

## [0.1.0] - 2026-12-04

- Первый перенос статики из `agoralar` (ADR-0023 S4): `index.html`,
  `static/app.js`, `static/style.css` как отдельный пакет `agoralar-ui`.
- CLI `agoralar-ui` печатает путь к статике, `--copy DIR` копирует в каталог.
- Поддержка отдельного origin через `window.AGORALAR_API_BASE`; запросы с
  cookie, raw-артефакты учитывают базу API.
- Сборка `npm run build` → `dist/`, проверка `npm run check`.
