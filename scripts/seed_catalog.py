#!/usr/bin/env python3
"""Build catalog/personas.json from catalog/modules/*.py"""

from __future__ import annotations

import importlib
import json
import pkgutil
from pathlib import Path

import catalog.modules as modules_pkg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog" / "personas.json"


def main() -> None:
    personas: list[dict] = []
    for modinfo in pkgutil.iter_modules(modules_pkg.__path__):
        if modinfo.name.startswith("_"):
            continue
        mod = importlib.import_module(f"catalog.modules.{modinfo.name}")
        personas.extend(mod.PERSONAS)
    personas.sort(key=lambda p: (p["group"], p["title"]))
    OUT.write_text(
        json.dumps({"version": 1, "personas": personas}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Wrote {len(personas)} personas to {OUT}")


if __name__ == "__main__":
    main()