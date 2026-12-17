"""One-time migration: add the schema-required fields to creature_lore_database.json records.

The stage-7 stat-image batch wrote records with an ad-hoc schema (id/creature/stats/lore_summary/...).
research/schemas/creature_lore_database.json requires: name, family, book, pdf_page, printed_page,
edition, habitat, behaviour, intelligence, society, numbers, abilities, relations, game_use, label.
check.py only enforces REQUIRED fields + a valid label + unique id (extra fields are allowed), so this
migration ADDS the required fields (mapped from the transcribed data) and KEEPS every extra field
(the full image-verified stat block is preserved for reference). Idempotent: safe to re-run.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "dnd", "creature_lore_database.json")

recs = json.load(open(DB, encoding="utf-8"))
n = 0
for r in recs:
    st = r.get("stats", {})
    # required lore fields, mapped from the transcribed data; existing values are overwritten only if absent
    r.setdefault("name", r.get("creature"))
    r.setdefault("family", r.get("family"))
    r.setdefault("book", r.get("source_book"))
    r.setdefault("pdf_page", r.get("page_pdf"))
    r.setdefault("printed_page", r.get("page_printed"))
    r.setdefault("edition", "2E")
    r.setdefault("habitat", st.get("climate_terrain", ""))
    r.setdefault("behaviour", r.get("lore_summary", ""))
    r.setdefault("intelligence", st.get("intelligence", ""))
    r.setdefault("society", st.get("organization", ""))
    r.setdefault("numbers", st.get("no_appearing", ""))
    ab = "; ".join(x for x in [st.get("special_attacks"), st.get("special_defenses")] if x)
    r.setdefault("abilities", ab)
    r.setdefault("relations", "")
    pr = r.get("pst_relation")
    r.setdefault("game_use", None if (not pr or pr.lower() == "none known") else pr)
    r.setdefault("label", "VERIFIED")  # stats transcribed from rendered, image-verified pages
    n += 1

json.dump(recs, open(DB, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"migrated {n} records; required fields added, extras preserved")