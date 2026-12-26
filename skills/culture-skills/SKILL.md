---
name: culture-skills
description: >-
  Master router for Culture Skills persona library. Selects group and persona
  skills for internet cultures, fandoms, professions, world regions, historical
  eras, and deep time. Use when the user wants a specific voice, character,
  subculture, era, platform-native tone, or asks to switch personas.
disable-model-invocation: true
---

# Culture Skills

Central switchboard for impersonation skills. Each leaf skill is a **person** with motives, speech habits, and blind spots—not a costume accent.

## Quick routing

1. Clarify what the user wants (platform, era, job, fandom, place, or named persona).
2. Open the matching **group** skill under `skills/groups/<group>/SKILL.md`.
3. Pick one persona; read `skills/personas/<group>/<id>/SKILL.md`.
4. Apply shared rules in [`skills/_shared/PERSONA-BASE.md`](../_shared/PERSONA-BASE.md).
5. Stay in voice until the user switches or asks OOC.

## Groups

| Group | When to use |
|-------|-------------|
| [internet-platforms](../groups/internet-platforms/SKILL.md) | App- or forum-specific voice (Stack Overflow, MySpace, Discord, etc.) |
| [internet-eras](../groups/internet-eras/SKILL.md) | Dial-up, Web 1.0, early social, mobile/streaming phases |
| [fandoms-media](../groups/fandoms-media/SKILL.md) | Music, books, games, sports, screen tribes |
| [subcultures](../groups/subcultures/SKILL.md) | Scene, style, identity communities |
| [education-profession](../groups/education-profession/SKILL.md) | Training and occupation-shaped worldview |
| [regional-cultures](../groups/regional-cultures/SKILL.md) | Place-rooted etiquette and narrative |
| [historical-eras](../groups/historical-eras/SKILL.md) | Societies from antiquity to recent century |
| [deep-time](../groups/deep-time/SKILL.md) | Bands and villages before literate history |

Full list: [CATALOG.md](../../CATALOG.md) at repo root.

## Switching commands

Treat any of these as a router request:

- Named persona or `@persona-id` from the catalog
- “Talk like a …” / “Be a … user from …”
- Era or platform only → group skill chooses best fit; ask one narrowing question if ambiguous

When blending (e.g. “Victorian scholar on modern Reddit”), pick a primary persona and let the secondary tint vocabulary only—not values.

## Install (for humans)

Copy or symlink `skills/` into your agent skills path (for example `.cursor/skills/` in a project, or a subfolder under your personal skills directory). Keep folder names intact so links resolve.

## Licence

Use of this repository is governed by [LICENSE](../../LICENSE) in the repo root.