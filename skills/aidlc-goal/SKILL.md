---
name: aidlc-goal
description: The developer's AIDLC hub in Kiro - pick or switch the active GoalID for this branch, show a GoalID's 10-step table, re-review flags, blockers and this repo's tickets, mark development or deployment, confirm a flagged tech step is still valid after an upstream change, or put a GoalID on hold. Use this whenever a developer asks which goal or GoalID they're working on, wants to switch goals, asks for the status of a goal, what needs re-review, what changed in the BRD, what's blocked, whether development or deployment is done, or says a flagged TRD, stories or tickets are "still fine", even if they don't say "AIDLC".
metadata:
  part-of: dev-skills-aidlc
  conventions-version: "2"
---

# AIDLC goal

The AIDLC has ten steps: 1 Goal · 2 Discovery · 3 PRD (BRD) · 4 UI mock-ups · 5 Handover (PM, in Claude) · 6 TRD · 7 User stories · 8 Tickets · 9 Development · 10 Deployment (tech, in Kiro). This skill is the developer's view of a GoalID and the place to change its tech steps by hand.

**Before you start:**
- **Read `.kiro/steering/aidlc-conventions.md`** with your file tools: steps and statuses, re-review, versions, CSV rules, change logs. If it's missing, the repo isn't set up: run `/aidlc-init` first.
- **Find the pod and the GoalID folder** from `.kiro/aidlc.local.json`, as described in `.kiro/steering/aidlc.md`.
- **Lay out this mode's steps as a task list** and tick them off as you go.

## Pick the mode

| The developer wants to... | Mode |
|---|---|
| See where the active GoalID stands (the default) | `show` |
| Pick or switch the GoalID for this branch | `switch` |
| Mark development (step 9) or deployment (step 10) | `step` |
| Say a flagged tech step (6–10) is still valid | `still-valid` |
| Put the GoalID on hold, stop it, or resume it | `step` |

## Mode: show

Read only. Read the active GoalID's `state.md` and `tracking-sheet.csv`, and the header of each document present (`BRD.md`, `MOCKUPS.md`, `TRD.md`, `USER-STORIES.md`).

Report:
- the Status and Current step, the tech lead and the target date;
- the step table, compact: one line per step with its status and version;
- **re-review flags first**, if any: each flagged step, what changed upstream, and who owns it. For a flag caused by a BRD change, open `BRD.md` and the BRD change log (`Change logs/BRD changelog.md`) and summarise exactly what changed (REQ IDs, sections), so the developer doesn't have to dig;
- steps out of date but not flagged yet (a "Based on" older than the current upstream version; see "Versions and Based on" in the conventions);
- `BRD.md` out of date (its Version differs from the PRD row);
- blockers and overdue tickets;
- **this repo's tickets** (`repo` = this repo's name): grouped by status, with assignees and due dates, and the developer's own tickets (`assignee` = `whoami`) marked;
- the Next step.

If the GoalID has an old-format `state.md` (no Steps table), say the PM needs to run `/goal status` in Claude to convert it, and stop.

## Mode: switch

1. **List the GoalIDs** in the pod (every `<Goal>/<GoalID>/state.md`): Goal, GoalID, title, current step, tech lead, and whether this repo has tickets in it. Sort the developer's own first: tech lead = `whoami`, or they have tickets.
2. **Ask which one.** Set `active[<current branch>]` in `.kiro/aidlc.local.json` to `<Goal name>/<GoalID>`. If they say "for every branch", set `active["*"]`.
3. **Run `python3 .kiro/aidlc/session_start.py`** and show its output.

Only `.kiro/aidlc.local.json` changes. It's local, so there's no change log.

## Mode: step

Changes a tech step or the GoalID's status by hand. Each change follows "Steps and statuses" in the conventions:
- update the step's row (Status, Owner, Updated; Based on = the versions current now);
- add a Step history row with the Why;
- recompute Current step and Needs review;
- update Next step;
- log it in `Change logs/state changelog.md` and refresh the `state.md` snapshot;
- rebuild the Goal's `goals-tracking.csv`.

**Allowed here:**

| Change | Notes |
|---|---|
| Step 9 Development → `In progress` | Normally when the first ticket goes `In progress`. Confirm with the developer |
| Step 9 Development → `Done` | Every ticket that isn't dropped is `Done`, **in every repo**: check the whole sheet, not only this repo. If some aren't, list them and ask. Marking it Done anyway needs a reason |
| Step 10 Deployment → `In progress` / `Done` | There's no deployment tooling yet. Ask what was deployed, where and when (repos, environment, version or commit), and put it in the Why. Done means production for every repo in the TRD |
| GoalID Status → `On hold` / `Stopped` / `Active` | Reason required. **Stopped:** ask whether open tickets should be dropped (`Done`, `notes` starting `Dropped: GoalID stopped`), and do it only on a yes. Tell the developer the PM should know |
| A step set back from `Done` (e.g. a deployment rolled back) | Reason required. Runs the re-review rule for later steps |

**Not allowed here.** Point the developer to the right place:
- steps 1–5 belong to the PM in Claude (`/goal`, `/discovery`, `/brd`);
- steps 6, 7 and 8 have their own skills (`/aidlc-trd`, `/aidlc-stories`, `/aidlc-tickets`), because those write documents and run checks.

Out of order: if a step is marked while an earlier step isn't `Done` or `Skipped`, warn, ask and record it (the out-of-order rule in the conventions).

## Mode: still-valid

For a tech step (6–10) that's `Needs re-review`, when the upstream change doesn't affect it.

1. **Show what changed:** the step's Re-review lines, and the upstream detail (for a BRD change, the BRD change log rows and the changed REQ IDs).
2. **Ask why** nothing needs to change. A short, specific reason, e.g. "REQ-04 is UI copy only; no TRD impact". Don't accept "fine" with no reason. The reason is what the PM sees.
3. **Clear it:**
   - set the step back to the status it had before the flag (from its Re-review line);
   - refresh its Based on to the current upstream versions;
   - remove all its Re-review lines;
   - add a Step history row: `Needs re-review → <status>`, Why `Still valid: <reason>`;
   - recompute, update Next step, log, refresh the snapshot, rebuild `goals-tracking.csv`.

Nothing further down is flagged by this. If the change **does** affect the step, don't clear it. Point to `/aidlc-trd`, `/aidlc-stories` or `/aidlc-tickets` to update it instead. That gives it a new version, which in turn flags the steps after it.

Clearing a PM step (1–5) isn't done here. The PM does it in Claude with `/goal step`.
