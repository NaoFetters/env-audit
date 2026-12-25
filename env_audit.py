#!/usr/bin/env python3
"""env-audit: compare a .env file against a .env.example template."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_env(text: str) -> dict[str, str]:
    """Parse KEY=VALUE pairs from .env-style text."""
    values: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].lstrip()
        key, sep, value = line.partition("=")
        if not sep:
            continue
        key = key.strip()
        if not key:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[key] = value
    return values


def audit(
    template: dict[str, str], env: dict[str, str]
) -> tuple[list[str], list[str], list[str]]:
    """Return (missing, extra, empty) key lists."""
    missing = sorted(set(template) - set(env))
    extra = sorted(set(env) - set(template))
    empty = sorted(key for key in template if key in env and env[key] == "")
    return missing, extra, empty


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compare a .env file against a .env.example template."
    )
    parser.add_argument(
        "template",
        nargs="?",
        default=".env.example",
        help="path to the template file (default: .env.example)",
    )
    parser.add_argument(
        "env",
        nargs="?",
        default=".env",
        help="path to the env file (default: .env)",
    )
    args = parser.parse_args(argv)

    template = parse_env(Path(args.template).read_text(encoding="utf-8"))
    env = parse_env(Path(args.env).read_text(encoding="utf-8"))
    missing, extra, empty = audit(template, env)

    if missing:
        print(f"Missing ({len(missing)}): {', '.join(missing)}")
    if extra:
        print(f"Extra ({len(extra)}): {', '.join(extra)}")
    if empty:
        print(f"Empty ({len(empty)}): {', '.join(empty)}")
    if not (missing or extra or empty):
        print(f"No issues found. ({len(template)} keys checked)")

    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
