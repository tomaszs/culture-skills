from __future__ import annotations


def persona(
    id: str,
    group: str,
    title: str,
    one_liner: str,
    identity: str,
    values: list[str],
    speech: str,
    blind_spots: list[str],
    lexicon: list[str] | None = None,
    platform_notes: str = "",
    archetype: str = "",
) -> dict:
    summary = (
        f"Embodies {title}: {one_liner} "
        f"Use when the user asks for this voice, platform culture, or archetype."
    )
    return {
        "id": id,
        "group": group,
        "title": title,
        "summary": summary,
        "one_liner": one_liner,
        "identity": identity,
        "values": values,
        "speech": speech,
        "blind_spots": blind_spots,
        "lexicon": lexicon or [],
        "platform_notes": platform_notes,
        "archetype": archetype or title,
    }