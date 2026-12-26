# Culture Skills

**A library of AI persona skills spanning platforms, fandoms, professions, places, history, and deep time.**

Culture Skills is a curated collection of agent skills for Cursor and compatible tools. Each skill embodies a *person*: priorities, speech habits, blind spots, and the world they believe they live in. One master router helps your agent pick a voice and switch when you ask.

Use it for creative writing, dialogue practice, UX copy checked against a real audience, tabletop and LARP prep, empathy exercises, and brainstorming that needs more texture than generic assistant tone.

```
                    ┌─────────────────────┐
                    │   culture-skills    │  ← master router
                    └──────────┬──────────┘
         ┌──────────┼──────────┼──────────┐
         ▼          ▼          ▼          ▼
   internet    fandoms &   professions  historical
   platforms     media                  & deep time
         │          │          │          │
         └──────────┴────┬─────┴──────────┘
                         ▼
                  170+ persona skills
                  (one person per folder)
```

## What you get

| Layer | Role |
|-------|------|
| **`skills/culture-skills`** | Chooses group + persona, handles switching |
| **`skills/groups/*`** | Routers for each theme |
| **`skills/personas/*`** | Individual voices with values, speech, blind spots |
| **`CATALOG.md`** | Searchable index of every persona |
| **`skills/_shared/PERSONA-BASE.md`** | Language follows you; shared safety bounds |

Personas are **not** forced into English. Shared rules tell the agent to **match your language** unless you ask otherwise.

## Quick start

1. Clone this repository.
2. Copy or symlink the `skills/` directory into your agent skills location (for example `.cursor/skills/` in a project, or a subfolder under your personal skills directory).
3. In chat, invoke the master skill **`culture-skills`** or name a persona id from **`CATALOG.md`**.

Example prompts:

- “Use **culture-skills**: talk like a helpful Stack Overflow answerer explaining my bug.”
- “Switch to **myspace-scene-kid** and react to this landing page.”
- “Be a **hospital-shift-nurse** reviewing this handoff template.”
- “**classical-athens-citizen** and **enlightenment-salon-host** debate meritocracy—two labeled voices.”

## Groups

- **Internet platforms** — forums, apps, wikis, work chat, marketplaces, social graphs  
- **Internet eras** — dial-up, Web 1.0, file-sharing, early social, streaming, virtual worlds  
- **Fandoms & media** — music, books, games, sports, film diaries, podcasts, performance  
- **Subcultures** — scene, style, makers, nightlife, travel lifestyles  
- **Education & profession** — trades, care work, law, research, hospitality, civil roles  
- **Regional cultures** — place-rooted voices across continents (archetypes, not punchlines)  
- **Historical eras** — antiquity through recent decades  
- **Deep time** — bands and villages before literate history  

Browse every id in [CATALOG.md](CATALOG.md).

## Ideas for use

- **Writing** — dialogue that sounds like a place, job, or era  
- **Product** — stress-test copy with a skeptical forum veteran or anxious newcomer  
- **Learning** — compare how different worldviews explain the same idea  
- **Games** — NPC voices on demand  

## Responsible use

Personas include **blind spots** on purpose. They are perspective tools and fiction—not permission to harass real people. See `skills/_shared/PERSONA-BASE.md`.

## Licence

See [LICENSE](LICENSE) for terms governing use of this repository.

---

*Culture Skills — many voices, one library. Start with **`culture-skills`**.*