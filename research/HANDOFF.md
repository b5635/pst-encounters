# Handoff: read this first

You are continuing a long project across many chats. The files are the memory; the chat is not.

**Were you asked to change the mod (a creature, a fight, a spell, an area)? Then go to [howto/README.md](howto/README.md).** This page is for
continuing the research.

## Prompt the owner pastes into a new chat

> Continue the PST encounters project in D:\pst-encounters. Read research/HANDOFF.md and follow it. Work through
> the next unfinished tasks in research/RESEARCH_STATUS.md, save as you go, and keep going until a natural stopping point.

## Start of a session

1. Read [RESEARCH_STATUS.md](RESEARCH_STATUS.md): phase, next tasks, open questions.
2. Read your stage in [PLAN.md](PLAN.md), plus "Ground rules" and "Facts that shape the plan" there.
3. Read [CONVENTIONS.md](CONVENTIONS.md) before writing any record or report.
4. Before any work on BG2 or IWD creatures, read [allowed_creatures.md](creatures/allowed_creatures.md). Nothing else may be used.
5. Open [BRIEF.md](BRIEF.md) only for the part your stage names. It is long.
6. Run `python -I research/tools/check.py`. It must pass before you build on the library.
7. Take the first task marked `next`. Mark it `doing`.

## While working

- Extract with scripts, then read the result and write the judgement. Never type stats by hand.
- Save after every area, creature family or book chapter. Assume the chat can end at any time.
- Fill the skeleton files. Their "Done when" line is the bar. Do not make a second file for the same subject.
- A surprise that changes the plan goes in PLAN.md "Facts that shape the plan" the same day, with its evidence.
- Ask the owner only what the files cannot answer. Put it in the status file under "Questions for the owner" and go on
  with something else.

## End of a session

1. Save findings and update the JSON/CSV files.
2. Update [MASTER_INDEX.md](MASTER_INDEX.md) if files were added or finished.
3. Update RESEARCH_STATUS.md: task states, counts, open questions, the next 3 concrete tasks, one log line.
4. Run `check.py` again and fix what it reports.
5. Tell the owner in a few lines what was found and what comes next.

## When a phase ends

Stop at the gate. Write the short summary PLAN.md asks for and wait for the owner's yes. Do not start the next phase on
your own, even if there is room left in the chat.
