---
name: aidlc-tickets
description: Create and manage a GoalID's tickets (AIDLC steps 8-9) in Kiro - make tickets in the pod's shared tracking-sheet.csv from this repo's user stories, build this repo's Kiro spec (.kiro/specs/<GoalID>/) from those tickets, sync the sheet and the spec both ways, start, comment on, block or finish a ticket, and mark tickets done when a spec task completes. Use this whenever a developer wants to create tickets or tasks for a goal, generate or refresh the Kiro spec for their repo, pull changes from the tracking sheet, says they're starting or finished a ticket, is blocked, wants to see their tickets, or when the ticket-done hook fires, even if they say "Jira tickets", "tasks" or "issues".
metadata:
  part-of: dev-skills-aidlc
  conventions-version: "2"
---

# AIDLC tickets

The AIDLC has ten steps: 1 Goal · 2 Discovery · 3 PRD (BRD) · 4 UI mock-ups · 5 Handover (PM, in Claude) · 6 TRD · 7 User stories · **8 Tickets · 9 Development** · 10 Deployment (tech, in Kiro).

Tickets replace Jira. They live in the GoalID's shared `tracking-sheet.csv`, which is **the source of truth**: PMs read it, developers in every repo write to it, and Claude's `/goal task` can update it too. Each repo turns its own tickets into a Kiro spec, `.kiro/specs/<GoalID>/`, and development happens by running that spec's tasks. When a task finishes, its ticket goes `Done` in the sheet.

Templates in this skill's folder (`~/.kiro/skills/aidlc-tickets/`): `references/spec-brief-template.md`.

**Before you start:**
- **Read `.kiro/steering/aidlc-conventions.md`** with your file tools, especially "CSV files" and "Many writers on one sheet". If it's missing, run `/aidlc-init` first.
- **Find the active GoalID's folder and this repo's name** (`repo`) from `.kiro/aidlc.local.json` (see `.kiro/steering/aidlc.md`).
- **Read `state.md`:** the step table, re-review flags and tech lead.
- **Lay out the mode's steps as a task list** and tick them off as you go. The hook-triggered "Mark a ticket done" is the exception: keep it quiet and short.

## Pick the mode

| The developer wants to... | Mode |
|---|---|
| Create tickets from this repo's stories (the default when step 8 isn't done for this repo) | `create` |
| Build or rebuild this repo's Kiro spec | `spec` |
| Pull sheet changes into the spec, and spec progress into the sheet | `sync` |
| Start, comment on, block, unblock, re-assign or drop a ticket; see my tickets | `update` |
| (Hook) a spec task finished | "Mark a ticket done" |

## Writing to the sheet (every mode)

The sheet has many writers: PMs, developers in other repos, a hook, and OneDrive syncing in the background. So every write does all of this:
1. If `~$tracking-sheet.csv` exists, the sheet is open in Excel on this machine. Ask the developer to close it. In the hook, don't write: say the next sync will retry.
2. Merge any OneDrive conflict copy (`tracking-sheet-<computer>.csv`) first: match rows by `task_id`, keep the newer `updated_at`, then show what was merged and say the copy can be deleted.
3. Upgrade an old header (no `story_id` or `repo` column) by adding the columns, blank.
4. Run the catch-up check against `Change logs/.snapshots/tracking-sheet.csv.txt`.
5. **Re-read the sheet right before writing.** Change only the rows you mean to; keep every other row as it is, apart from date formats. Set `updated_at` on changed rows.
6. Log each change in `Change logs/tracking-sheet changelog.md` (Section = ticket ID, old → new), then refresh the snapshot.
7. Refresh `state.md` (see "Refreshing state.md" below) and rebuild the Goal's `goals-tracking.csv`.

## Mode: create

1. **Check the inputs.**
   - Read `USER-STORIES.md`. Step 7 should be `Done`. If not, follow the out-of-order rule: warn, ask, record.
   - If step 8 is `Needs re-review`, start with what changed in the stories, and update existing tickets (via `sync`) rather than duplicating them.
2. **This repo's stories:** active stories whose `Repo` is this repo's name. Skip those that already have tickets (rows with that `story_id`), and say which ones. If the developer is the tech lead and asks for every repo, include all repos, but each repo still builds its own spec.
3. **Draft tickets:** usually **one per story**. Split a story into several only if it's clearly more than a few days or has separable parts (e.g. API, then UI). Each row:

   | Column | Value |
   |---|---|
   | `task_id` | `<GoalID>-US<nn>-T<n>`: the story number, then the next free `T` for that story |
   | `title` | short, at most about 8 words |
   | `story_id`, `req_id`, `repo` | from the story |
   | `assignee` | ask: a `whoami` username, or blank |
   | `status` | `To do` |
   | `due_date` | proposed from the unit of work's End date in TRD §5. Confirm with the developer; blank if unknown |
   | `notes` | the story line and its acceptance criteria numbers, plus anything the split needs |
   | `comments` | blank |

4. **Show the tickets and confirm**, then write them (see "Writing to the sheet").
5. **Step 8 in `state.md`:**
   - set it to `In progress` if it isn't already, with Based on `USER-STORIES v<x.y>`;
   - when **every active story, in every repo**, has at least one ticket, suggest step 8 `Done` and ask the tech lead;
   - Next step: `Assign tickets and set due dates` if any lack them, otherwise `Build the spec (/aidlc-tickets spec) in each repo`.
6. **Offer `spec`** for this repo.

## Mode: spec

Builds `.kiro/specs/<GoalID>/` for **this repo only**. The spec name is the GoalID.

1. **Write the brief** `.kiro/specs/<GoalID>/aidlc-brief.md` from the template:
   - this repo's active stories, in full, with their EARS acceptance criteria;
   - the TRD contracts and design points that involve this repo;
   - this repo's tickets;
   - what it was built from (TRD, stories and sheet versions or times).
2. **Build the spec in Kiro's own format**, as you normally do for a requirements-first spec, from the brief:
   - **`requirements.md`:** this repo's stories, with their EARS acceptance criteria as written. Don't reword them into something different: they're agreed with the PM's requirements.
   - **`design.md`:** this repo's part of the design, summarised from TRD §2–§3, with the path to the full TRD (`.aidlc/pod/<Goal>/<GoalID>/TRD.md`). Ground it in this repo's code. Don't redesign what the TRD decided; if the code shows the TRD is wrong, say so and suggest updating the TRD with `/aidlc-trd`.
   - **`tasks.md`:** **one task per ticket**, and each task's title **starts with the short ticket ID** (`US03-T1: <ticket title>`). Sub-steps under a task are fine. Order tasks by dependency. Don't add tasks with no ticket. If something needs doing, create a ticket for it first (`update`, add a `US00` technical ticket), so the business can see it.
3. **If the spec already exists**, don't overwrite it. Do a `sync` instead, and show what would change.
4. **Record** `last_sync[<GoalID>]` = now in `.kiro/aidlc.local.json`.
5. **Tell the developer** the spec is ready, and to commit `.kiro/specs/<GoalID>/`. Then they can run tasks from `tasks.md` as usual. If Kiro's "Sync Files" button on `tasks.md` regenerates tasks, check every task title still starts with its ticket ID.

## Mode: sync

The sheet wins. This mode brings this repo's spec in line with the sheet, and sends finished spec tasks back to the sheet.

1. Read this repo's tickets from the sheet (merge conflict copies first), this repo's `tasks.md`, and `aidlc-brief.md`.
2. **Sheet → spec:**
   - a **new ticket** for this repo → add a task, titled with its ticket ID;
   - a **dropped ticket** → mark its task completed and prefix its title `DROPPED:`, so it's never run;
   - a ticket set to **`Done`** in the sheet (e.g. by a teammate) → mark its task completed;
   - **title changes** → update the task title, keeping the ID prefix;
   - **changed stories** (USER-STORIES has a newer version than the brief says) → update `requirements.md` for the changed stories, and add or adjust tasks.
3. **Spec → sheet:** a task that's completed in `tasks.md` but whose ticket isn't `Done` → set the ticket `Done`, via "Writing to the sheet".
4. **Clear the re-review flag:** if step 8 was `Needs re-review` and the tickets now match the stories, update the brief, then clear it. Set step 8 back to its previous status with Based on refreshed, and Why `Re-synced with USER-STORIES v<x.y>`.
5. Update the brief's "Built from", and set `last_sync[<GoalID>]` = now.
6. **Show** what changed on each side. Assignee and due-date changes don't touch the spec. Just list them, especially the developer's own.

## Mode: update

Like `/goal task` in Claude, for one or a few tickets:

| Request | Change |
|---|---|
| My tickets | Nothing. List tickets with `assignee` = `whoami`, by status, with due dates, blocked and overdue ones marked |
| Starting a ticket | `status` → `In progress`, and `assignee` → `whoami` if blank |
| Finished | `status` → `Done`, and mark its task in `tasks.md` completed |
| Comment | Replace `comments` |
| Blocked / unblocked | `comments` → `Blocked: <reason and what it waits on>`, or replace it once unblocked |
| Re-assign, re-date, rename | `assignee`, `due_date` (`YYYY-MM-DD`), `title` |
| Add a technical ticket | `<GoalID>-US00-T<n>`, the next free number. Ask what it's for. Then add a task to the spec |
| Drop | `status` → `Done`, and `notes` starts with `Dropped: <why>`. Never delete the row |

A single plainly-stated change needs no extra confirmation. Several rows, or anything inferred: show them first. Write via "Writing to the sheet".

## Mark a ticket done (from the hook)

The `PostTaskExec` hook asks for this after a spec task finishes. Keep it short.

1. Take the ticket ID from the start of the finished task's title (`US03-T1` → `<GoalID>-US03-T1`, where the GoalID is the spec folder's name). If there's no ID, or the spec isn't an AIDLC spec, stop silently.
2. If the ticket is already `Done`, stop.
3. Check the Excel lock (`~$tracking-sheet.csv`). If it's there, say "Ticket `<id>` not marked done: the sheet is open in Excel. The next sync will retry", and stop.
4. Set `status` → `Done` via "Writing to the sheet". Log Section = ticket ID, What changed `To do/In progress → Done (spec task completed)`.
5. Say one line: `Ticket <id> marked Done (x / y done for this repo).` Add any suggestion from the refresh, e.g. "All tickets are done: mark development done with /aidlc-goal step?". Don't change step 9 without asking.

## Refreshing state.md

After any sheet change:
1. **Tickets:** `x / y done` across all repos (dropped don't count).
2. **Planned finish:** the latest ticket `due_date` if tickets have due dates; otherwise TRD §5's proposed finish. Add to Decisions needed if it's after the Target date.
3. **Blockers:** `Blocked:` comments and overdue tickets.
4. **Suggestions**, shown with their evidence, and changed only on a yes:
   - step 9 is `Not started` and a ticket is `In progress` or `Done` → step 9 `In progress`;
   - step 9 is `In progress` and every non-dropped ticket in every repo is `Done` → step 9 `Done`;
   - every active story has a ticket → step 8 `Done`.
5. **Recompute** Current step and Needs review, and update Next step.
6. **Write `state.md` only if something changed:** log it, refresh the snapshot, rebuild `goals-tracking.csv`.
