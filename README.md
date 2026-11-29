# AgoraLar UI

Отдельный интерфейс [AgoraLar](https://github.com/authorlarciss/AgoraLar):
статика поверх HTTP API v1. Продукт отдаёт API и обслуживает внешний каталог,
поэтому UI можно менять, не пересобирая продукт (ADR-0023 S4).

## Установка и запуск

```bash
pip install agoralar-ui
agoralar serve          # UI находится сам (entry point agoralar.ui)
```

Явный вариант и внешний origin:

```bash
agoralar serve --ui "$(agoralar-ui path)" --allow-origin http://127.0.0.1:5173
```

`agoralar-ui` печатает путь к статике; `agoralar-ui --copy dist` копирует её в
`dist/` (например, для внешнего статического сервера). Встроенная статика в
колесе `agoralar` осталась deprecated fallback'ом.

## Отдельный origin

UI по умолчанию работает same-origin. Для отдельного origin задайте базу API
до загрузки `app.js`:

```html
<script>window.AGORALAR_API_BASE = 'http://127.0.0.1:8000';</script>
```

Запросы идут с `credentials: include`; продукт проверяет `--allow-origin` и
сессионную cookie. Тогда UI можно держать на любом статическом сервере:

```bash
npm run build
npx http-server dist -p 5173
agoralar serve --port 8000 --allow-origin http://127.0.0.1:5173 --ui dist
```

## Разработка

```bash
npm run check      # node --check + маркеры API-контракта
npm run build      # dist/ = index.html + static/
python -m pytest   # пакет, путь, копирование
```

Версия пакета — версия UI. Совместимость с API: `requires_api = ">=1,<2"`,
то есть UI 0.x работает с API v1.

MIT.
