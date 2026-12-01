"""Пакет UI: статика на месте, CLI отдаёт путь и копирует файлы."""

from __future__ import annotations

from pathlib import Path

import pytest

from agoralar_ui import REQUIRES_API, __version__, path, resolve
from agoralar_ui.__main__ import main

ROOT = Path(__file__).resolve().parents[1]


def test_static_files_are_packaged() -> None:
    ui = path()
    assert (ui / "index.html").is_file()
    assert (ui / "static" / "app.js").is_file()
    assert (ui / "static" / "style.css").is_file()


def test_index_references_static_assets() -> None:
    html = (path() / "index.html").read_text(encoding="utf-8")
    assert "/static/app.js" in html
    assert "/static/style.css" in html


def test_app_knows_api_base_and_raw_artifacts() -> None:
    app = (path() / "static" / "app.js").read_text(encoding="utf-8")
    assert "AGORALAR_API_BASE" in app
    assert "/api/v1" in app
    assert "artifactRawUrl" in app


def test_cli_prints_path(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == str(path())


def test_cli_accepts_explicit_path_command(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["path"]) == 0
    assert capsys.readouterr().out.strip() == str(path())


def test_cli_copies_to_directory(tmp_path: Path) -> None:
    target = tmp_path / "dist"
    assert main(["--copy", str(target)]) == 0
    assert (target / "index.html").is_file()
    assert (target / "static" / "app.js").is_file()


def test_version_matches_pyproject() -> None:
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert f'version = "{__version__}"' in text


def test_resolve_describes_ui_for_product() -> None:
    info = resolve()
    assert info["path"] == str(path())
    assert info["version"] == __version__
    assert info["requires_api"] == REQUIRES_API == ">=1,<2"


def test_app_understands_date_and_text_kinds() -> None:
    app = (path() / "static" / "app.js").read_text(encoding="utf-8")
    assert "kind === 'date'" in app, "дата вводится календарём и переводится в секунды"
    assert "kind === 'text'" in app, "текст — отдельный тип значения"
    assert "facetText" in app, "показ значений учитывает тип"


def test_list_supports_sorting_by_axis() -> None:
    app = (path() / "static" / "app.js").read_text(encoding="utf-8")
    assert "params.set('sort'" in app, "сортировка уходит на сервер (B4)"
    assert "renderSortBar" in app, "колонки-кнопки сортировки"
    assert "sortbar" in (path() / "index.html").read_text(encoding="utf-8")


def test_saved_views_roundtrip_in_storage() -> None:
    app = (path() / "static" / "app.js").read_text(encoding="utf-8")
    assert "agoralar.views" in app, "виды хранятся под своим ключом"
    assert "applyView" in app and "renderViews" in app
    assert "localStorage" in app, "виды живут на клиенте, без сервера"
