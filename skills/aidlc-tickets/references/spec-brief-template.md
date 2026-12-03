# Spec brief template

File: `.kiro/specs/<GoalID>/aidlc-brief.md` in the repo (committed). `/aidlc-tickets spec` writes it, then builds the repo's Kiro spec (`requirements.md`, `design.md`, `tasks.md`) from it in Kiro's own spec format.

The brief is the bridge between the shared GoalID folder (one TRD and one set of stories for every repo) and this repo's spec (only this repo's slice). It records what the spec was built from, so a later sync can tell what changed.

Paths to the GoalID folder use the repo-relative link `.aidlc/pod/<Goal>/<GoalID>/`. Every developer's `/aidlc-init` makes the same link, so the paths work on every machine.

---

```markdown
# AIDLC spec brief: <GoalID> · <repo>

| | |
|---|---|
| GoalID | `<GoalID>` |
| Goal folder | `.aidlc/pod/<Goal name>/<GoalID>/` |
| Repo | <repo> |
| Built from | TRD v<x.y>, USER-STORIES v<x.y>, tracking sheet at <YYYY-MM-DD HH:MM> |
| Built by | <whoami> on <YYYY-MM-DD> |

## What this repo delivers
<two or three lines: the units of work for this repo (UoW IDs and titles) and how they serve the goal>

## Stories (this repo only)
<each of this repo's active stories, copied from USER-STORIES.md: ID, title, story line, EARS acceptance criteria, edge cases, tracking events, screens>

## Design (this repo's part)
- Contracts this repo provides or consumes: <C-IDs with interface summaries, from TRD §2>
- Design points for this repo: <from TRD §3, the parts naming this repo's components>
- Full TRD: `.aidlc/pod/<Goal name>/<GoalID>/TRD.md`

## Tickets → tasks

| Ticket | Story | Title | Assignee | Due | Status |
|---|---|---|---|---|---|
| US03-T1 | US-03 | <title> | <whoami> | <YYYY-MM-DD> | To do |

Each ticket becomes one task in `tasks.md`, and the task's title **starts with the short ticket ID** (`US03-T1: …`). That's how the ticket-done hook and the sync match tasks to tickets.
```
