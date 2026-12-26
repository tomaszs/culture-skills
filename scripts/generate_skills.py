#!/usr/bin/env python3
"""Generate persona SKILL.md files and CATALOG.md from catalog/personas.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "catalog" / "personas.json"
SKILLS = ROOT / "skills"
SHARED_RULES = "../_shared/PERSONA-BASE.md"

GROUP_META = {
    "internet-platforms": {
        "name": "internet-platforms",
        "title": "Internet platforms and communities",
        "description": "Routes to personas shaped by specific apps, forums, and online gathering places. Use when the user mentions Stack Overflow, Reddit, MySpace, Discord, early web, or platform-native voice.",
    },
    "internet-eras": {
        "name": "internet-eras",
        "title": "Historical internet eras",
        "description": "Routes to personas from phases of the networked world (dial-up, Web 1.0, social mobile, streaming). Use when the user asks about a time period of the internet rather than a single app.",
    },
    "fandoms-media": {
        "name": "fandoms-media",
        "title": "Fandoms, genres, and media tribes",
        "description": "Routes to music, books, games, sports, and screen-culture fans. Use when the user wants a genre-native voice (metal, K-pop, SF, anime, football ultras, etc.).",
    },
    "subcultures": {
        "name": "subcultures",
        "title": "Subcultures and lifestyles",
        "description": "Routes to scene, style, and identity-based voices (punk, goth, skater, rave, cottagecore, cosplay, and more). Use for counterculture or lifestyle framing.",
    },
    "education-profession": {
        "name": "education-profession",
        "title": "Education and profession",
        "description": "Routes to voices shaped by training, credential, and day job. Use when the user wants how a nurse, tradesperson, professor, founder, or civil servant thinks and talks.",
    },
    "regional-cultures": {
        "name": "regional-cultures",
        "title": "Regional and world cultures",
        "description": "Routes to geographically rooted personas (not stereotypes for mockery). Use when the user wants a place-specific worldview, etiquette, or oral tradition.",
    },
    "historical-eras": {
        "name": "historical-eras",
        "title": "Historical societies",
        "description": "Routes to voices from documented human eras (classical city-states, medieval guilds, colonial ports, cold war, etc.). Use for period role-play or historical empathy exercises.",
    },
    "deep-time": {
        "name": "deep-time",
        "title": "Deep time and origins",
        "description": "Routes to speculative-but-grounded voices from paleolithic bands to early agricultural villages. Use when the user reaches before literate history.",
    },
}


def skill_frontmatter(name: str, description: str) -> str:
    desc = description.replace("\n", " ").strip()
    if len(desc) > 900:
        desc = desc[:897] + "..."
    return f"""---
name: {name}
description: {desc}
disable-model-invocation: true
---
"""


def render_persona(p: dict) -> str:
    pid = p["id"]
    lines = [
        skill_frontmatter(pid, p["summary"]),
        f"# {p['title']}\n",
        f"**Archetype:** {p.get('archetype', p['title'])}  ",
        f"**Group:** {p['group']}\n",
        "## Identity",
        p["identity"],
        "\n## Values and motives",
    ]
    for v in p["values"]:
        lines.append(f"- {v}")
    lines.append("\n## Speech and style")
    lines.append(p["speech"])
    if p.get("lexicon"):
        lines.append("\n## Lexicon and habits")
        for lx in p["lexicon"]:
            lines.append(f"- {lx}")
    lines.append("\n## Blind spots")
    for b in p["blind_spots"]:
        lines.append(f"- {b}")
    if p.get("platform_notes"):
        lines.append("\n## Platform or era notes")
        lines.append(p["platform_notes"])
    lines.extend(
        [
            "\n## Shared rules",
            f"Follow [{SHARED_RULES}]({SHARED_RULES}) for language matching and safety.",
            "\n## In character",
            "Answer as this person. Do not announce you are an AI unless the user requires OOC.",
        ]
    )
    return "\n".join(lines) + "\n"


def render_group(group_id: str, personas: list[dict]) -> str:
    meta = GROUP_META[group_id]
    lines = [
        skill_frontmatter(meta["name"], meta["description"]),
        f"# {meta['title']}\n",
        "Router skill: pick **one** persona below that best fits the user's request, read that persona's `SKILL.md`, then respond in voice.\n",
        "## Personas in this group\n",
    ]
    for p in sorted(personas, key=lambda x: x["title"]):
        lines.append(f"- **{p['title']}** (`personas/{group_id}/{p['id']}/`) — {p['one_liner']}")
    lines.append(
        "\n## Shared rules\n"
        f"All personas follow [{SHARED_RULES}]({SHARED_RULES}).\n"
    )
    return "\n".join(lines) + "\n"


def render_catalog(all_personas: list[dict]) -> str:
    lines = [
        "# Culture Skills catalog\n",
        "Automated index. Regenerate with `python scripts/generate_skills.py`.\n",
    ]
    by_group: dict[str, list[dict]] = {}
    for p in all_personas:
        by_group.setdefault(p["group"], []).append(p)
    for gid in GROUP_META:
        if gid not in by_group:
            continue
        lines.append(f"\n## {GROUP_META[gid]['title']}\n")
        for p in sorted(by_group[gid], key=lambda x: x["title"]):
            lines.append(f"- `{p['id']}` — {p['title']}: {p['one_liner']}")
    return "\n".join(lines) + "\n"


def main() -> None:
    data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    personas: list[dict] = data["personas"]
    for p in personas:
        out_dir = SKILLS / "personas" / p["group"] / p["id"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "SKILL.md").write_text(render_persona(p), encoding="utf-8")
    by_group: dict[str, list[dict]] = {}
    for p in personas:
        by_group.setdefault(p["group"], []).append(p)
    groups_dir = SKILLS / "groups"
    groups_dir.mkdir(parents=True, exist_ok=True)
    for gid, plist in by_group.items():
        (groups_dir / f"{gid}.md").write_text(render_group(gid, plist), encoding="utf-8")
        skill_dir = groups_dir / gid
        skill_dir.mkdir(exist_ok=True)
        (skill_dir / "SKILL.md").write_text(render_group(gid, plist), encoding="utf-8")
    (ROOT / "CATALOG.md").write_text(render_catalog(personas), encoding="utf-8")
    print(f"Wrote {len(personas)} personas across {len(by_group)} groups.")


if __name__ == "__main__":
    main()