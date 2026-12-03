# state.md template

File: `<Pod>/<Goal name>/<GoalID>/state.md`. `/goal add` creates it, and every skill on both sides (Claude and Kiro) keeps it current. The rules are in "Steps and statuses", "Versions and Based on" and "state.md" in [CONVENTIONS.md](CONVENTIONS.md).

`state.md` is the source of truth for the GoalID's row in `goals-tracking.csv`, so keep the labels exactly as written:

| state.md | goals-tracking.csv column |
|---|---|
| GoalID | `goal_id` |
| Title | `title` |
| Status | `status` |
| Current step | `current_step` |
| Needs review | `needs_review` |
| PM owner | `pm_owner` |
| Tech lead | `tech_lead` |
| Tickets | `tickets_done`, `tickets_total` (from "x / y done") |
| Target date | `target_date` |
| Next step (first line) | `next_step` |
| Updated | `updated_at` |

Copy the values as plain text: drop the backticks around the GoalID, and keep "Not set" as written.

Rules:
- **Current step** and **Needs review** are derived from the Steps table. Recompute them whenever a step row changes; never type them by hand.
- **Status** is `Active`, `On hold (<why>)` or `Stopped (<why>)`.
- **Target date** starts as the end of the goal's time frame (from `GOAL.md`). It changes only when the user sets a new one, with a reason in the history.
- **Planned finish:** see "state.md" in CONVENTIONS.md. If it's after the Target date, add a line under Decisions needed.
- **Blockers** lists every ticket whose `comments` start with `Blocked:` and every overdue ticket, or "None".
- **Re-review** has one line per step that is `Needs re-review`, saying what changed upstream. Write "None" when empty.
- **Step history** is append-only, oldest first.
- **Steps 2 and 4** are the only ones that can be `Skipped`.

---

```markdown
# <GoalID>: State

| | |
|---|---|
| GoalID | `<GoalID>` |
| Title | <GoalID title from GOAL.md> |
| Status | Active |
| Current step | 1 Goal |
| Needs review | 0 |
| PM owner | <whoami username> |
| Tech lead | Not set |
| Target date | <YYYY-MM-DD> |
| Planned finish | Not set |
| Tickets | 0 / 0 done |
| Updated | <YYYY-MM-DD HH:MM> |

## Steps
| # | Step | Status | Version | Based on | Owner | Updated |
|---|---|---|---|---|---|---|
| 1 | Goal | Done | r1 | — | <PM owner> | <YYYY-MM-DD> |
| 2 | Discovery | Not started | | | | |
| 3 | PRD (BRD) | Not started | | | | |
| 4 | UI mock-ups | Not started | | | | |
| 5 | Handover | Not started | | | | |
| 6 | TRD | Not started | | | | |
| 7 | User stories | Not started | | | | |
| 8 | Tickets | Not started | | | | |
| 9 | Development | Not started | | | | |
| 10 | Deployment | Not started | | | | |

## Re-review
None

## Blockers
None

## Next step
<one line: what happens next and who does it, e.g. "Discovery (/discovery) or write the PRD (/brd), owner shrey.sharma">

## Decisions needed
None

## Step history
| Date | Step | From → To | Who | Why |
|---|---|---|---|---|
| <YYYY-MM-DD> | 1 Goal | — → Done | <whoami> | GoalID created (GOAL r1) |
```

Example of a flagged step, after the BRD changed once the TRD was done:

```markdown
| 3 | PRD (BRD) | Done | v1.1 | GOAL r2 | shrey.sharma | 2026-11-30 |
...
| 6 | TRD | Needs re-review | v1.0 | BRD v1.0, MOCKUPS v1.0 | ravi.k | 2026-11-30 |

## Re-review
- Step 6 TRD: was Done. Step 3 PRD (BRD) changed v1.0 → v1.1: REQ-04 added (pay-later for repeat buyers).
```
