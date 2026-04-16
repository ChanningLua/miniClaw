#!/usr/bin/env python3
"""Lightweight repository checks for open-source maintenance."""

from __future__ import annotations

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "README.zh.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SUPPORT.md",
    ".editorconfig",
    ".gitattributes",
    ".env.example",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/pull_request_template.md",
    ".github/workflows/ci.yml",
]


def require_files() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        raise SystemExit("Missing required files:\n- " + "\n- ".join(sorted(missing)))


def fail_on_generated_artifacts() -> None:
    generated = sorted(
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and (path.name == ".DS_Store" or path.suffix == ".pyc")
    )
    if generated:
        raise SystemExit(
            "Generated artifacts must not be committed:\n- " + "\n- ".join(generated)
        )


def parse_python_sources() -> None:
    python_files = sorted(
        path
        for path in ROOT.rglob("*.py")
        if ".venv/" not in path.as_posix()
    )
    failures: list[str] = []
    for path in python_files:
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            failures.append(f"{path.relative_to(ROOT)}:{exc.lineno}: {exc.msg}")
    if failures:
        raise SystemExit("Python syntax errors:\n- " + "\n- ".join(failures))


def check_bilingual_structure() -> None:
    session_root = ROOT / "sessions"
    required_langs = ["en", "zh"]
    manifests: dict[str, dict[str, set[str]]] = {}

    for lang in required_langs:
        lang_dir = session_root / lang
        manifests[lang] = {
            "py": {path.stem for path in lang_dir.glob("*.py")},
            "md": {path.stem for path in lang_dir.glob("*.md")},
        }
        if manifests[lang]["py"] != manifests[lang]["md"]:
            raise SystemExit(
                f"{lang} sessions do not have matching .py and .md files."
            )

    if manifests["en"]["py"] != manifests["zh"]["py"]:
        raise SystemExit("English and Chinese session sets are out of sync.")


def main() -> None:
    require_files()
    fail_on_generated_artifacts()
    parse_python_sources()
    check_bilingual_structure()
    print("Repository health checks passed.")


if __name__ == "__main__":
    main()
