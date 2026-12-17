# Finishing the research with Duet

Duet gets the repo, not the games or the books. It can do the desk work from the decoded data. Anything that needs
the game running or a book page stays on the PC.

## Setup

1. Push this repo to GitHub. Keep it private if you don't want the game data public.
2. Get the repo into the Duet workspace: ask it to `git clone` the URL, or upload a zip. Give it access to this one repo only.
3. Paste the prompt below. Start a new chat per task and paste it again. The files carry the progress.
4. Review each branch before merging it.

## Tasks, in order

| # | Task | Output | Where |
|---|---|---|---|
| 1 | BG2 and IWD second pass: duplicates, townsfolk, cutscene helpers (5.3, 6.3) | `creatures/porting_triage.csv` and `.md` | Duet |
| 2 | Family reports for what is left (5.4, 6.4) | reports under `creatures/` | Duet |
| 3 | Engine, WeiDU and existing mods (stage 8), from IESDP and the web | `technical/`, `implementation/`, `mods/` | Duet |
| 4 | Rulings in [OWNER_REVIEW.md](OWNER_REVIEW.md) | your answers, written in that file | You |
| 5 | Port test ([port_test.md](technical/animation_system/port_test.md)) | Q1 and Q2 answered | You, on the PC |
| 6 | Comparison and G1 summary (stage 9) | `final_recommendations/` | Duet, after 1-5 |

Do task 5 early. If sprites don't run in PST:EE, the plan changes. Stop at gate G1 and read the summary.

## Paste this into Duet

> You are continuing the PST encounters research project in this git repo. Read CLAUDE.md, research/HANDOFF.md,
> research/RESEARCH_STATUS.md, research/PLAN.md, research/CONVENTIONS.md and research/DUET.md first, and follow them.
>
> You are on a cloud machine. The games, the sandbox and the book PDFs are not here. Never claim you checked them.
> Tools that open a game (`Game(...)` in ie.py) will fail, so read the decoded data instead: research/.cache/ holds
> are, are_bg2ee, are_iwdee, cre, dlg, itm_spl, maps, scripts, spawn, area_packets and opcode_names.json, and the CSV files
> sit next to the reports. are_bg2ee may contain leftover PST areas, so check names against BG2 before counting.
> For lore use research/dnd/ only. For engine docs clone https://github.com/Gibberlings3/iesdp into research/iesdp-master.
>
> Take the first unfinished Duet task in research/DUET.md. Work on a branch named duet/<task>. Do one family or topic at a
> time and commit after each. Cite a file for every fact and use the labels in CONVENTIONS.md. If something needs the game,
> a book or my decision, label it UNKNOWN, add it to the questions in RESEARCH_STATUS.md and move on.
>
> Don't write mod code, don't start anything after gate G1, don't change allowed_creatures.md, and don't overwrite the
> decoded data. Before you stop, run `python3 -I research/tools/check.py`, fix what it reports, update
> RESEARCH_STATUS.md, then tell me what you finished, what is uncertain and what comes next.
