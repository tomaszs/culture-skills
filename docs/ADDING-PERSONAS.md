# Adding personas

1. Pick a group under `catalog/modules/` or create a new module file.
2. Use `persona()` from `catalog/_persona.py` with distinct **values**, **speech**, and **blind spots**.
3. Run:

```powershell
$env:PYTHONPATH = "."
python scripts/seed_catalog.py
python scripts/generate_skills.py
```

4. If you add a new group id, register it in `GROUP_META` inside `scripts/generate_skills.py`.

Keep personas fictional archetypes. Avoid imitating living private individuals. For sensitive communities, prefer respect, accuracy, and harm limits in blind-spot notes.