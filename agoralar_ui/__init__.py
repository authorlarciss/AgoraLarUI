"""AgoraLar UI: статика поверх HTTP API v1.

Пакет нужен только чтобы доставить файлы: `agoralar_ui.path()` — каталог с
`index.html` и `static/`, который продукт отдаёт через
`agoralar serve --ui <каталог>`. Никакой логики здесь нет.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

#: Каталог со статикой UI (в колесе — внутри пакета).
UI_DIR = Path(__file__).resolve().parent

#: Диапазон HTTP API, с которым работает этот UI (якорь совместимости).
REQUIRES_API = ">=1,<2"


def path() -> Path:
    """Путь к каталогу статики для `agoralar serve --ui`."""
    return UI_DIR


def resolve() -> dict[str, Any]:
    """Описание UI для автопоиска продуктом (entry point `agoralar.ui`)."""
    return {
        "path": str(UI_DIR),
        "version": __version__,
        "requires_api": REQUIRES_API,
    }


__all__ = ["REQUIRES_API", "UI_DIR", "path", "resolve"]
__version__ = "0.2.0"
