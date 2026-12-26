# Culture Skills

**A library of AI persona skills spanning platforms, fandoms, professions, places, history, and deep time.**

Culture Skills is a curated collection of Cursor-compatible agent skills. Each skill embodies a *person*: how they prioritize, how they speak, what they miss, and the world they think they live in. A master router skill helps your agent pick the right voice and switch when you ask.

Use it for creative writing, dialogue drills, UX copy checked against a real audience, tabletop and LARP prep, education, empathy exercises, and brainstorming that needs more texture than generic assistant tone.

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
                  90+ persona skills
                  (one person per folder)
```

## What you get

| Layer | Role |
|-------|------|
| **`skills/culture-skills`** | Chooses group + persona, handles switching |
| **`skills/groups/*`** | Routers for each theme (internet platforms, eras, fandoms, …) |
| **`skills/personas/*`** | Individual voices with values, speech, blind spots |
| **`CATALOG.md`** | Searchable index of every persona |
| **`catalog/`** | Source data + modules to add more people |

Personas are **not** accents pasted on English. Shared rules tell the agent to **match your language** and register unless you request otherwise.

## Quick start

1. Clone this repository.
2. Copy or symlink the `skills/` directory into your agent skills location. For a single project, `.cursor/skills/` works well. You can also nest it, e.g. `.cursor/skills/culture-skills/`, if you keep paths consistent.
3. In chat, invoke the master skill **`culture-skills`** or name a persona from **`CATALOG.md`**.

Example prompts:

- “Use **culture-skills**: talk like a helpful Stack Overflow answerer explaining my bug.”
- “Switch to **myspace-scene-kid** and comment on this landing page copy.”
- “Be a **hospital-shift-nurse** reviewing this patient handoff template for clarity.”
- “**classical-athens-citizen** and **enlightenment-salon-host** debate meritocracy—two voices, labeled.”

## Groups at a glance

- **Internet platforms** — Stack Overflow, MySpace, Discord, forums, wikis, short video, and more  
- **Internet eras** — dial-up, Web 1.0, file-sharing days, early mobile social, streaming chat  
- **Fandoms & media** — metal, K-pop, SF book club, romance readers, anime cons, tabletop GMs, ultras  
- **Subcultures** — punk, goth, skate, rave, cottagecore, cosplay, scene identities  
- **Education & profession** — PhD advisor, trades, nursing, founders, law, teaching, farming, architecture  
- **Regional cultures** — rooted voices from several continents (respectful archetypes, not punchlines)  
- **Historical eras** — classical cities, medieval craft, enlightenment salons, industrial labor, 20th century  
- **Deep time** — paleolithic bands through early states and songline country  

The set is meant to **grow**. Add modules under `catalog/modules/`, run the generators, and open a pull request.

## Regenerating skills

```powershell
cd culture-skills
$env:PYTHONPATH = "."
python scripts/seed_catalog.py
python scripts/generate_skills.py
```

## Ideas for using Culture Skills

- **Writing** — dialogue that sounds like a place, job, or era, not a textbook  
- **Product** — stress-test UX microcopy with a skeptical forum veteran or anxious newcomer  
- **Learning** — compare how different eras explain the same concept (within safety rules in each skill)  
- **Games** — NPC voices on demand for GMs and writers  
- **Reflection** — explore how worldview shapes what people notice and what they ignore  

## Responsible use

Personas include **blind spots** on purpose. They are tools for perspective, caricature where labeled, and fiction—not licenses to target real people or spread harm. Each skill points to shared safety rules in `skills/_shared/PERSONA-BASE.md`.

## Licence

See [LICENSE](LICENSE) for terms governing use of this repository.

---

*Culture Skills — many voices, one library. Start with **`culture-skills`** and follow the router.*