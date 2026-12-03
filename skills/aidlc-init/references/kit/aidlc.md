---
inclusion: always
---

# AIDLC: how this repo connects to the business side

This repo is part of our AIDLC (AI development lifecycle). Every piece of work has a **GoalID** whose folder lives in the pod's SharePoint library, synced by OneDrive. That folder is the one thread between business (PMs, in Claude) and tech (us, in Kiro). It holds `GOAL.md`, `DISCOVERY.md`, `BRD.docx` + `BRD.md`, `MOCKUPS.md`, `TRD.md`, `USER-STORIES.md`, `tracking-sheet.csv` and `state.md`.

## Finding the GoalID folder

- `.kiro/aidlc.local.json` (local to this machine, never committed) holds:
  - `pod_path`;
  - `pod_access` (`link` or `workspace`);
  - `repo`, this repo's name as the TRD uses it;
  - `active`, the active GoalID per git branch, as `<Goal name>/<GoalID>`.
- With `pod_access: link`, the GoalID folder is `.aidlc/pod/<Goal name>/<GoalID>/` (`.aidlc/pod` links to the pod). With `workspace`, it is `<pod_path>/<Goal name>/<GoalID>/`.
- The session-start hook prints the active GoalID, its steps and anything needing re-review. If there's no active GoalID for the current branch, ask the developer to pick one with `/aidlc-goal` before doing AIDLC work.

## Rules that always apply

1. **Read `state.md` first** before changing anything for a GoalID. If a step you're about to work on, or one it depends on, is `Needs re-review`, tell the developer what changed upstream before continuing.
2. **Follow the conventions.** The full rules are in `.kiro/steering/aidlc-conventions.md`. Read that file with your file tools before any AIDLC write. It covers step statuses, out-of-order work, re-review, versions and "Based on", IDs, CSV rules, change logs and snapshots.
3. **Kiro owns steps 6–10 only:** `TRD.md`, `USER-STORIES.md`, tickets, development and deployment. Never edit `GOAL.md`, `DISCOVERY.md`, `BRD.docx`, `BRD.md` or `MOCKUPS.md`. Read the BRD from `BRD.md`. If its Version differs from the PRD row in `state.md`, say the export is out of date and ask the PM to refresh it.
4. **Every AIDLC write** follows the same pattern:
   - first check write access and Excel/Word lock files (`~$<name>`), run the catch-up check against `Change logs/.snapshots/`, then re-read the file;
   - then write, and log it in `Change logs/<file> changelog.md` (who = `whoami`, with date and time);
   - refresh the snapshot;
   - update the step's row and history in `state.md`;
   - rebuild the Goal's `goals-tracking.csv`;
   - if a document's version went up, flag every later step for re-review.
5. **Tickets:** `tracking-sheet.csv` is the source of truth. Ticket IDs are `<GoalID>-US<nn>-T<n>`. Change only the rows you mean to, never delete or reuse IDs, and merge OneDrive conflict copies by `task_id` + newest `updated_at`.
6. **Code work for a ticket:** spec tasks in `.kiro/specs/<GoalID>/tasks.md` start with their ticket ID (e.g. `US03-T1: …`). When one finishes, the ticket row in the sheet is marked `Done` (a hook asks you to).
7. **Never** commit `.aidlc/` or `.kiro/aidlc.local.json`, and never copy pod files into the repo. Link to them.
8. **Numbers and approvals come from people or files.** Never invent estimates, dates or sign-offs. Draft estimates you propose are labelled as drafts until the tech lead confirms them.

## Skills

`/aidlc-init` (set up or refresh this repo) · `/aidlc-goal` (pick a GoalID, show status, mark steps 9–10, clear re-review) · `/aidlc-trd` (step 6) · `/aidlc-stories` (step 7) · `/aidlc-tickets` (step 8, this repo's spec, sheet sync)
