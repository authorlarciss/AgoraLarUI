"""AgoraLar UI: статика поверх HTTP API v1.

Пакет нужен только чтобы доставить файлы: `agoralar_ui.path()` — каталог с
`index.html` и `static/`, который продукт отдаёт через
`agoralar serve --ui <каталог>`. Никакой логики здесь нет.
"""

from __future__ import annotations

from pathlib import Path

#: Каталог со статикой UI (в колесе — внутри пакета).
UI_DIR = Path(__file__).resolve().parent


def path() -> Path:
    """Путь к каталогу статики для `agoralar serve --ui`."""
    return UI_DIR


__all__ = ["UI_DIR", "path"]
__version__ = "0.1.0"
