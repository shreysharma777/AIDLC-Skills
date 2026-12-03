<!-- Synced from pm-skills CONVENTIONS.md, version 2, on 2026-11-28. Do not edit here: edit pm-skills and run sync-conventions.sh. -->

# Conventions

**Conventions version: 2** (2026-11-28)

The shared rules for the whole AIDLC: the PM skills in Claude (`/goal`, `/discovery`, `/brd`) and the dev skills in Kiro (`/aidlc-*`). Every skill on both sides follows everything here. When a skill says "see CONVENTIONS.md", this is the file. "The agent" means Claude or Kiro, whichever is running.

This file lives in `pm-skills`. `dev-skills-aidlc` holds a copy that says which version it was synced from. **A change here means updating the copy too**, or the two sides drift apart.

## The lifecycle

One GoalID moves through ten steps. The GoalID folder on SharePoint holds every step's output, and that's the thread that connects business and tech.

| # | Step | Optional | Side | Output | Skill |
|---|---|---|---|---|---|
| 1 | Goal | | PM (Claude) | `GOAL.md` | `/goal add` |
| 2 | Discovery | Yes | PM (Claude) | `DISCOVERY.md` | `/discovery` |
| 3 | PRD (BRD) | | PM (Claude) | `BRD.docx` (+ `BRD.md` export) | `/brd` |
| 4 | UI mock-ups | Yes | PM / design (Claude) | `MOCKUPS.md` + files in `Artifacts/` | `/discovery mockups` |
| 5 | Handover | | PM (Claude) | Tech lead set in `state.md` + handover message | `/brd handover` |
| 6 | TRD | | Tech (Kiro) | `TRD.md` | `/aidlc-trd` |
| 7 | User stories | | Tech (Kiro) | `USER-STORIES.md` | `/aidlc-stories` |
| 8 | Tickets | | Tech (Kiro) | Rows in `tracking-sheet.csv` | `/aidlc-tickets` |
| 9 | Development | | Tech (Kiro) | Ticket statuses (and each repo's `.kiro/specs/<GoalID>/`) | Kiro specs + hooks |
| 10 | Deployment | | Tech | Marked by hand for now | `/goal step`, `/aidlc-goal` |

- **Each side edits only its own steps' files.** Claude never edits `TRD.md`, `USER-STORIES.md` or ticket rows a developer owns, except through `/goal task` when a person asks. Kiro never edits `GOAL.md`, `DISCOVERY.md`, `BRD.docx`, `BRD.md` or `MOCKUPS.md`. Both sides read everything.
- **The order is the intended order, not a lock.** Steps can be done out of order (see "Steps and statuses").

There is no company layer and no Jira.

## Folder structure

```
<Pod>/                                   one pod (team); holds many Goals
  <Goal name>/                           a Goal = a project; readable folder name
    goals-tracking.csv                   one row per GoalID (rebuilt from each state.md)
    <GoalID>/                            a GoalID = a sub-project, e.g. checkout-emi-calculator
      GOAL.md                            step 1
      DISCOVERY.md                       step 2 (optional)
      BRD.docx                           step 3, our PRD format
      BRD.md                             step 3, plain-text export of BRD.docx for Kiro (derived)
      MOCKUPS.md                         step 4 (optional): index of mock-ups in Artifacts/
      TRD.md                             step 6
      USER-STORIES.md                    step 7
      tracking-sheet.csv                 steps 8–9: tickets and their status
      state.md                           the step table: where this GoalID is
      Artifacts/                         designs, mock-ups and media only
      Change logs/                       one change log per file above (not for derived files)
        .snapshots/                      text copies used to spot edits made outside the agent
```

Don't create other files or folders in a GoalID or Goal folder. People and skills on both sides rely on this layout.

### Where am I?

**Claude** can be opened at any level. Work it out from the files, looking from the working folder upward:

| The folder contains… | It is a… |
|---|---|
| `state.md` | GoalID folder |
| `goals-tracking.csv` | Goal folder |
| one or more Goal folders | Pod folder |

- Default to the GoalID or Goal you are in. If you're higher up and the user's words don't make it clear which Goal or GoalID they mean, list them and ask.
- If nothing matches (e.g. a brand-new pod with no Goals yet), ask the user to confirm that the working folder is their pod folder before creating anything in it. Never create Goal folders in a guessed location: in a OneDrive-synced library, a folder in the wrong place is invisible to the team.
- A GoalID folder without `state.md`, or a Goal folder without `goals-tracking.csv`, is damaged. Say so and offer to repair it (`/goal status` rebuilds what it can).

**Kiro** works in a code repo. `/aidlc-init` links the repo to the pod folder:
- `.aidlc/pod` is a symlink (a directory junction on Windows) to the pod folder as synced by OneDrive on that machine;
- `.kiro/aidlc.local.json` stores the pod path and the active GoalID per branch.

The GoalID folder is then `.aidlc/pod/<Goal name>/<GoalID>/`. Both are per-developer and gitignored. Committed: `.kiro/steering/aidlc.md`, `.kiro/hooks/aidlc-*.json` and `.kiro/specs/<GoalID>/`.

## IDs

| Thing | Format | Example | Made in |
|---|---|---|---|
| GoalID | `<goal-slug>-<short-name>` | `checkout-emi-calculator` | step 1 |
| Key result / success metric | `<GoalID>/KR1`, `KR2`, … | `checkout-emi-calculator/KR1` | step 3 |
| Requirement | `REQ-01`, `REQ-02`, … within a GoalID | `REQ-03` | step 3 |
| Mock-up screen | `MU-01`, `MU-02`, … within a GoalID | `MU-03` | step 4 |
| Contract (across teams) | `C-01`, `C-02`, … within a GoalID | `C-02` | step 6 |
| Unit of work | `UoW-01`, `UoW-02`, … within a GoalID | `UoW-02` | step 6 |
| User story | `US-01`, `US-02`, … within a GoalID | `US-07` | step 7 |
| Ticket | `<GoalID>-US<nn>-T<n>` | `checkout-emi-calculator-US07-T2` | step 8 |

- **GoalID:** lowercase letters, digits and hyphens only, at most 40 characters, unique in the pod. The folder name is the GoalID.
- **Goal slug:** the prefix all GoalIDs in a Goal share. For a Goal's first GoalID, derive it from the Goal folder name (lowercase, spaces to hyphens, other characters dropped, e.g. `Checkout` → `checkout`) and confirm it with the user. After that, reuse the prefix the existing GoalIDs use, even if the Goal folder is later renamed.
- **Ticket IDs come from their story**, so developers in different repos can't create the same ID before OneDrive syncs. The `T<n>` counter is per story. A purely technical ticket with no story uses `US00` (e.g. `<GoalID>-US00-T3`). Tickets with older IDs (`<GoalID>-T01`) stay valid.
- **IDs never change and are never reused.** Other files point to them. A dropped requirement, unit of work, story or ticket is marked as dropped, not deleted.

## Who and when

- **Who** is the output of `whoami` on the user's machine (on Windows, drop the `DOMAIN\` part). Don't ask the user for their name.
- **Date** is `YYYY-MM-DD`. **Time** is 24-hour `HH:MM` with the timezone (`date +"%H:%M %Z"`, e.g. `14:32 IST`). `updated_at` fields use `YYYY-MM-DD HH:MM`.

## Steps and statuses

`state.md` holds a table with one row per step (template: `.kiro/aidlc/state-template.md` (installed in each repo by /aidlc-init)):

`# | Step | Status | Version | Based on | Owner | Updated`

| Status | Meaning |
|---|---|
| `Not started` | Nothing done yet |
| `In progress` | Being worked on |
| `In review` | Written and waiting for sign-off (steps 3 and 6 have formal sign-off; other steps may use it too) |
| `Done` | Finished (for steps 3 and 6: approved) |
| `Skipped` | Deliberately not done. **Optional steps (2, 4) only** |
| `Needs re-review` | Was started or done, but an earlier step has changed since. See "Re-review" |

Each skill sets the status of its own step. Every status change:
- updates the step's row (Status, Version, Based on, Owner, Updated);
- adds a row to the step history in `state.md` (Date | Step | From → To | Who | Why);
- is logged in `state changelog.md`;
- rebuilds `goals-tracking.csv`.

**Derived values** (never typed by hand):
- **Current step:** the first step, from 1 to 10, that isn't `Done` or `Skipped`.
- **Needs review:** how many steps are `Needs re-review`.

**GoalID status** is separate from the steps and sits in the `state.md` header: `Active`, `On hold` or `Stopped`, always with a reason. Steps keep their statuses while a GoalID is on hold.

### Out of order

Starting or changing a step when an earlier step isn't `Done` or `Skipped` is allowed:
1. **Warn** the user which earlier steps aren't finished, and what that risks (e.g. "the TRD will be based on an unapproved BRD").
2. **Ask** whether to continue. Stop if they say no.
3. **Record** it in the step history: Why = `Started before step <n> (<step>) was done`.
4. Set **Based on** to whatever versions exist now. When those earlier steps later get a new version, the re-review rule flags this step.

### Re-review

Any change to a step means every later step has to be looked at again.

- **When it triggers:** a step gets a **new version** (see "Versions"). For a step with no document (5 Handover, 8 Tickets, 9 Development, 10 Deployment), that means its row was set back from `Done`.
- **What it does:** every later step whose status is `In progress`, `In review` or `Done` becomes `Needs re-review`. Steps that are `Not started` or `Skipped` stay as they are. A step that's **already** `Needs re-review` stays flagged but **gets another Re-review line** for the new change, so its owner sees everything that changed, not just the first thing.
- **What it records:** for each flagged step, a line in the "Re-review" section of `state.md`: `Step <n> <step>: was <status>. Step <m> <step> changed <old version> → <new version>: <what changed>`. Then a history row and a log entry.
- **Who clears it:** the flagged step's owner (the side that owns it), in one of two ways:
  - **Update it.** Change the output to fit, which gives it a new version and refreshes Based on. That in turn flags the steps after it, which is correct: they now need another look too.
  - **Confirm it's still valid.** Record why nothing needs to change, refresh Based on to the current upstream versions, and set the status back to what it was before the flag. Nothing further down is flagged by this.

  Either way, remove all of the step's lines from the Re-review section, and log it.
- **Nothing is blocked.** Work can continue while steps are flagged. Every skill shows the open flags before it starts, and Kiro shows them at the start of every session.

## Versions and "Based on"

Every step output carries a version, so a later step can say what it was built on.

| Output | Version format | Bumped when |
|---|---|---|
| `GOAL.md` | `Revision` r1, r2, … | Any change to the goal |
| `BRD.docx` (`BRD.md` copies it) | `Version` 0.1, 0.2, … 1.0 on approval, 1.1 … | Once per session that changes it; 1.0, 2.0 … on approval |
| `DISCOVERY.md`, `MOCKUPS.md`, `TRD.md`, `USER-STORIES.md` | `Version` 0.1, 0.2, … 1.0 when Done, 1.1 … | Once per session that changes it; next whole number when the step goes `Done` |
| Tickets (step 8) | No file version. The step row's Based on names the stories version they came from | |

- Every document's header has a **Based on** row listing the versions it was built from, e.g. `GOAL r2, DISCOVERY v1.0, BRD v1.1`. The step row in `state.md` repeats it. Each entry is the file's name without its extension, a space, then its version, separated by commas: `GOAL`, `DISCOVERY`, `BRD`, `MOCKUPS`, `TRD`, `USER-STORIES`. Scripts compare these exactly, so don't vary the spelling.
- **Which upstream versions count:**

  | Step | Based on |
  |---|---|
  | 2 Discovery | Goal |
  | 3 PRD | Goal, Discovery (if done) |
  | 4 Mock-ups | PRD |
  | 6 TRD | PRD, Mock-ups (if done) |
  | 7 Stories | TRD, PRD |
  | 8 Tickets | Stories |

  Handover, development and deployment record the versions current when they happened.
- **A mismatch means stale.** If a step's Based on names an older version than the current one upstream, and the step isn't already flagged, treat it as `Needs re-review` and say why. `/goal status` and Kiro's session start both check this.

## Before writing any file

1. **Write access.** Check the folder is writable (e.g. `test -w <folder>`). If not, stop and tell the user to ask the pod or Goal owner for edit access. After saving, mention that a OneDrive sync error on the file means they don't have edit rights in SharePoint.
2. **Lock files.** If `~$<file name>` sits next to the file, it's open in Word or Excel on this computer. Ask the user to close it first. Remind them that if a teammate has it open, it's safest to wait. An automatic write (a hook) doesn't ask: it skips the write, says why, and leaves it for the next sync.
3. **Catch-up check** (see "Change logs" below): find and log any edits made outside the agent since the last logged edit.
4. **Open re-review flags:** show any that touch the step you're about to change.
5. **Re-read the file from disk right before changing it**, never from an earlier read. Teammates edit these files too, and OneDrive syncs their changes in the background.
6. **Ask for missing information in one message**, and don't re-ask for anything the user already gave or a file already says.

After writing, **log the change**, **refresh the snapshot**, and if the version changed, **run the re-review rule**.

## Documents

**Markdown documents** (`GOAL.md`, `DISCOVERY.md`, `MOCKUPS.md`, `TRD.md`, `USER-STORIES.md`, `state.md`):
- Each starts with a title and a two-column header table. Keep the header labels and section names exactly as in the templates, because the skills on both sides find values by those labels.
- Edit them in place. There are no tracked changes in Markdown; the change log is the record.

**`BRD.docx`** (Claude only):
- Create and edit it with the `docx` skill. If it isn't available, write the same content as `BRD.md` only, and tell the user you did.
- Edit it as **tracked changes**, so the team can see and accept them, rather than overwriting.
- **`BRD.md` export:** whenever Claude saves `BRD.docx`, and whenever the catch-up check finds a hand edit to it, Claude rewrites `BRD.md` next to it. That's the document's text with tracked changes accepted, the same header table first (including Version), and Markdown headings and tables. `BRD.md` is derived: no change log, never edited by hand, and Kiro reads it instead of the `.docx`.
- **Version check:** if the Version in `BRD.md` differs from the BRD row in `state.md`, the export is out of date. Kiro says so and asks the PM to run any `/brd` or `/goal status` to refresh it.

## CSV files

Both CSVs are UTF-8, comma-separated, and have the header row exactly as below, in this column order. Quote any field that contains a comma, quote or line break, and double any quote inside it.

### tracking-sheet.csv (one per GoalID)

```
task_id,title,story_id,req_id,repo,assignee,status,due_date,notes,comments,updated_at
```

| Column | Meaning |
|---|---|
| `task_id` | `<GoalID>-US<nn>-T<n>`, never reused |
| `title` | Short ticket name |
| `story_id` | The user story it delivers (`US-07`); blank only for purely technical tickets the tech lead adds |
| `req_id` | The BRD requirement behind that story (`REQ-03`) |
| `repo` | The repo (or team) that does it, as named in the TRD |
| `assignee` | Developer's `whoami` username; blank until assigned |
| `status` | `To do`, `In progress` or `Done`. A dropped ticket gets `Done` with `Dropped: <why>` in `notes` |
| `due_date` | `YYYY-MM-DD`; blank until the tech team sets it |
| `notes` | What the ticket is |
| `comments` | The developer's current comment. A new comment replaces the old one (the change log keeps the history). A comment starting `Blocked:` is an open blocker; replace it once unblocked |
| `updated_at` | When the row last changed |

- **The sheet is the source of truth for tickets.** Each repo's Kiro `tasks.md` follows it, not the other way round.
- **Progress** = tickets with status `Done` (not dropped) ÷ all tickets that aren't dropped.
- **Overdue** = `due_date` is in the past and status isn't `Done`.
- **An older sheet** (without `story_id` and `repo`) is upgraded by adding the two columns, blank, in place. Log it.

### Many writers on one sheet

PMs, developers in several repos and a Kiro hook all write to the same sheet, and OneDrive syncs it in the background.
- **Change only the rows you mean to change.** Re-read the sheet right before writing, and keep every other row exactly as it is, apart from fixing date formats.
- **OneDrive conflict copy** (e.g. `tracking-sheet-<computer name>.csv`): merge, don't rebuild. Match rows by `task_id`, keep the row with the newer `updated_at`, and add rows that exist only in the copy. Show the user what was merged, log it, then tell them the copy can be deleted.

### goals-tracking.csv (one per Goal)

```
goal_id,title,status,current_step,needs_review,pm_owner,tech_lead,tickets_done,tickets_total,target_date,next_step,updated_at
```

Every value comes from the GoalID's `state.md` (`current_step` as `<n> <step>`, e.g. `6 TRD`). **Never patch one row: rebuild the whole file** from every GoalID folder's `state.md`, one row per GoalID, sorted by `goal_id`. Do this whenever any `state.md` in the Goal changes, and whenever `/goal list` or `/goal status` runs. A rebuild also repairs hand edits and conflict copies, so if you see a conflict copy, tell the user it can be deleted once the rebuild is done. `goals-tracking.csv` has no change log, because it's derived.

An older `goals-tracking.csv` (with `state`, `tasks_done`, `tasks_total` columns) is replaced by the rebuild.

### Editing CSVs that people also open in Excel

- Excel can rewrite dates (`2026-12-05` → `05/12/2026`) and drop quotes when it saves. When reading, accept any clear date format. If a date could be read two ways (e.g. `05/12/2026`: 5 December or 12 May?), ask the user. Don't guess. When writing, always write `YYYY-MM-DD`. Never treat a format-only change as a content change in the catch-up check.
- Set `updated_at` on every row you change.

## state.md

`state.md` is the source of truth for a GoalID's steps, owners, ticket counts and next step. Whenever a skill changes the tracking sheet, it recounts the tickets, updates Blockers (every `Blocked:` comment and every overdue ticket), and works out the planned finish. Then it rebuilds `goals-tracking.csv`.

**Planned finish** is the latest ticket `due_date` once tickets have due dates. Before that, it's the last date in the TRD's proposed timeline. Otherwise it's `Not set`.

**Older format:** a `state.md` with a single `State` row is converted once into the step table by `/goal status`. It keeps the old history under "State history (before v2)".

## Change logs

Every file in a GoalID folder has its own change log in `Change logs/`, except derived files (`BRD.md`) and `Artifacts/` content:

| File | Change log |
|---|---|
| `GOAL.md` | `Change logs/GOAL changelog.md` |
| `DISCOVERY.md` | `Change logs/DISCOVERY changelog.md` |
| `BRD.docx` | `Change logs/BRD changelog.md` |
| `MOCKUPS.md` | `Change logs/MOCKUPS changelog.md` |
| `TRD.md` | `Change logs/TRD changelog.md` |
| `USER-STORIES.md` | `Change logs/USER-STORIES changelog.md` |
| `tracking-sheet.csv` | `Change logs/tracking-sheet changelog.md` |
| `state.md` | `Change logs/state changelog.md` |

Format (create the file with this header the first time):

```markdown
# BRD change log: checkout-emi-calculator

| Date | Time | Who | Section | What changed |
|---|---|---|---|---|
| 2026-11-27 | 14:32 IST | shrey.sharma | REQ-03 | Priority Should → Must |
```

- **Section** is where the change is: a section name or an ID (REQ, UoW, US, KR), a ticket ID for the tracking sheet, or a step / section name for `state.md`.
- **What changed** is specific enough to understand without opening the file (old → new for values). One row per logical change. Group a batch (e.g. "Added US03-T1 … US05-T2 from stories v1.0") into one row. Include version bumps.
- Append only. Never edit or delete earlier rows.

### Snapshots and the catch-up check

People also edit these files directly in Word, Excel or a text editor, and the agent can't see that. The snapshots let it notice those edits.

- **After every logged edit**, save a plain-text copy of the file to `Change logs/.snapshots/<file name>.txt` (e.g. `BRD.docx.txt`). For `.docx`, save the extracted text with tracked changes shown as accepted. For `.csv` and `.md`, save a straight copy. Always use the same extraction method, so the comparison is fair.
- **Before the agent's next edit** to a GoalID's files (and for every file when `/goal status` or Kiro's session start runs), extract the current text the same way and compare it with the snapshot:
  - **Same:** carry on.
  - **Different:** show the user a short summary of what changed (sections, rows, old → new). Ask who made it and what it was. Propose a "What changed" line from the diff, and let the user confirm or correct it. Log it with the time the check ran and the person they name (or `unknown (edited outside the agent)` if they don't know). Refresh the snapshot. If the change should have raised the version (e.g. someone edited an approved TRD by hand), raise it and run the re-review rule. Then carry on.
  - **No snapshot yet** (e.g. a file just appeared): log a `File added` row and save the snapshot.
- Ignore Excel-only format changes in CSVs (date format, quoting), as described above.

## Keep it honest

- Numbers come from the files or from the user. If a number isn't there, write "To confirm" or "Not available". Never estimate, invent or "round off" a baseline, target, date, estimate or count. Made-up numbers look authoritative and get copied into decisions.
- Only record approvals, sign-offs, status changes and decisions that the user tells you have happened. Never infer them. Suggested status changes are shown with their evidence and made only after the user says yes.
