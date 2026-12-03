# USER-STORIES.md template

File: `<Pod>/<Goal name>/<GoalID>/USER-STORIES.md`. Step 7, written in Kiro by `/aidlc-stories`.

There is **one file per GoalID**, covering every team and repo. Stories come from the TRD's units of work. Each story belongs to **one unit of work, and so to one repo**, so each repo's Kiro spec can take just its own stories. Tickets (step 8) are made from stories and carry their IDs (`<GoalID>-US03-T1`), so story IDs must stay stable.

Acceptance criteria use **EARS**, the same notation Kiro specs use, so they can go straight into a repo's `requirements.md`:
- `WHEN <event> THE SYSTEM SHALL <response>`
- `IF <unwanted condition> THEN THE SYSTEM SHALL <response>`
- `WHILE <state> THE SYSTEM SHALL <response>`
- `WHERE <feature is included> THE SYSTEM SHALL <response>`
- `THE SYSTEM SHALL <response>` (always)

Keep the header labels, the summary table columns and the story block labels exactly as written, because the skills and the session-start script read them.

---

```markdown
# <GoalID title>: User stories

| | |
|---|---|
| Document | USER-STORIES |
| GoalID | `<GoalID>` |
| Version | 0.1 |
| Status | Draft / In review / Done |
| Based on | TRD v<x.y>, BRD v<x.y> |
| Owner | <tech lead whoami> |
| Last updated | <YYYY-MM-DD> |

## Summary

| US | Title | REQ | UoW | Repo | Screens | Status |
|---|---|---|---|---|---|---|
| US-01 | <short title> | REQ-01 | UoW-01 | <repo> | MU-01 | Active / Dropped |

## Stories

### US-01 <short title>
- **Story:** As a <user or system>, I want <capability> so that <benefit>.
- **REQ:** REQ-01 · **UoW:** UoW-01 · **Repo:** <repo> · **Contracts:** C-01 · **Screens:** MU-01
- **Acceptance criteria:**
  1. WHEN <event> THE SYSTEM SHALL <response>
  2. IF <unwanted condition> THEN THE SYSTEM SHALL <response>
- **Edge cases:** <BRD §6 cases this story handles>
- **Tracking:** <BRD §7 events this story fires>
- **Notes:** <anything a developer needs that isn't above>

## Coverage

| UoW | Stories |
|---|---|
| UoW-01 | US-01, US-02 |

| REQ | Stories |
|---|---|
| REQ-01 | US-01 |

Every unit of work and every active requirement has at least one story. A gap is listed here with the reason.
```
