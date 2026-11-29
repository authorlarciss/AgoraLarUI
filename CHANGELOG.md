# Changelog

## [0.2.0] - 2026-11-29

### Added

- Entry point `agoralar.ui`: продукт находит установленный UI сам, без `--ui`.
- `requires_api = ">=1,<2"` — якорь совместимости UI с HTTP API.
- `resolve()` — описание (путь, версия, диапазон API) для автопоиска.

## [0.1.1] - 2026-11-29

### Fixed

- `agoralar-ui path` — документированная команда теперь принимается (раньше
  работал только вызов без аргументов, а `$(agoralar-ui path)` печатал ошибку).

## [0.1.0] - 2026-11-29

- Первый перенос статики из `agoralar` (ADR-0023 S4): `index.html`,
  `static/app.js`, `static/style.css` как отдельный пакет `agoralar-ui`.
- CLI `agoralar-ui` печатает путь к статике, `--copy DIR` копирует в каталог.
- Поддержка отдельного origin через `window.AGORALAR_API_BASE`; запросы с
  cookie, raw-артефакты учитывают базу API.
- Сборка `npm run build` → `dist/`, проверка `npm run check`.
