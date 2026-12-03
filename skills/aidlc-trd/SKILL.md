---
name: aidlc-trd
description: Write, review and approve a GoalID's TRD (TRD.md in the pod's GoalID folder, AIDLC step 6) in Kiro - the technical design that delivers the PM's approved BRD - covering requirement coverage, contracts across teams (APIs, events, shared data), the overall design grounded in the code, units of work with estimates, a proposed timeline, risks and answers to the BRD's engineering questions. Use this whenever a developer or tech lead wants to write or update the TRD, technical design or tech spec for a goal, define contracts between teams, break work into units, estimate or plan a timeline, respond to a BRD change that flagged the TRD for re-review, or get the TRD approved, even if they say "design doc" instead of TRD.
metadata:
  part-of: dev-skills-aidlc
  conventions-version: "2"
---

# AIDLC TRD

The AIDLC has ten steps: 1 Goal · 2 Discovery · 3 PRD (BRD) · 4 UI mock-ups · 5 Handover (PM, in Claude) · **6 TRD** · 7 User stories · 8 Tickets · 9 Development · 10 Deployment (tech, in Kiro).

The TRD turns the PM's BRD into a plan the tech team can deliver. There's **one TRD per GoalID**, shared by every team and repo, and it lives in the GoalID folder so business and tech see the same thing. User stories are written from its units of work, and its timeline gives the business a planned finish.

Template: `references/trd-template.md` in this skill's folder (`~/.kiro/skills/aidlc-trd/`).

**Before you start:**
- **Read `.kiro/steering/aidlc-conventions.md`** with your file tools. If it's missing, run `/aidlc-init` first.
- **Find the active GoalID's folder** from `.kiro/aidlc.local.json` (see `.kiro/steering/aidlc.md`). If there's no active GoalID for this branch, ask the developer to pick one (`/aidlc-goal switch`).
- **Read `state.md`:** the step table, re-review flags, tech lead and target date.
- **Lay out the mode's steps as a task list** and tick them off as you go.

## Pick the mode

| The developer wants to... | Mode |
|---|---|
| Write the TRD, or change parts of it (the default) | `write` |
| Check the TRD is ready, and send it for sign-off | `review` |
| Record the tech lead's sign-off | `approve` |

## Mode: write

### 1. Check the inputs

- **Handover:** step 5 should be `Done`. If it isn't, the BRD may still change: follow the out-of-order rule (warn, ask, record).
- **The BRD:** read `BRD.md`, never `BRD.docx`. If `BRD.md` is missing, or its Version differs from step 3's Version in `state.md`, say the export is out of date and ask the developer to get the PM to refresh it (`/brd` or `/goal status` in Claude). Continue only if they say so, and note it in §6.
- **Also read:**
  - `GOAL.md` (goal, out of scope);
  - `DISCOVERY.md` if present;
  - `MOCKUPS.md` and the screens it points to, if present.
- **Re-review:** if step 6 is `Needs re-review`, start by showing what changed upstream. For a BRD change, read `Change logs/BRD changelog.md` for the exact REQs and sections. Then update only the affected parts (see "Updating"), or, if nothing is affected, use `/aidlc-goal still-valid`.
- **An old `TRD.docx`** in the GoalID folder (from before TRDs moved to Markdown) can be the starting point. Extract its text (macOS: `textutil -convert txt -stdout TRD.docx`) and carry over what still holds. Never edit the `.docx`.
- **The code:** read the parts of **this repo** that the design touches, so the design fits what exists. Other teams' repos aren't visible here. For their side, ask the tech lead, or write the contract as `Proposed` for that team to confirm. Never invent another team's internals.

### 2. Gather (one message)

Ask only for what the files and code don't say:
- the teams and repos involved, as they should be named (they must match each repo's `/aidlc-init` name);
- constraints: dates, people, freezes, dependencies on other projects;
- estimates, if the tech lead already has them;
- anything already agreed with other teams.

### 3. Write it, section by section

Order: §1 Overview (with requirement coverage) → §2 Contracts → §3 Design → §4 Units of work → §5 Timeline → §6 Risks and questions. For each section: draft → show → confirm → save (see "Saving").

- **§1 coverage:** every active requirement in `BRD.md` §5 appears, with the units of work that deliver it. A requirement the design can't meet is said plainly here and in §6. Don't drop it quietly.
- **§2 contracts:** every interaction that crosses a team or repo boundary gets a contract `C-01…` with interface, payloads, errors and behaviour. Status is `Proposed` until the consumer team's lead agrees. Record who agreed and when, as the developer tells you; never assume it.
- **§3 design:** grounded in this repo's real code (name the modules, services and tables it changes). Cover every BRD §6 edge case and every §7 tracking event. No hand-waving like "the service will handle it".
- **§4 units of work:** `UoW-01…`, one team or repo each, linked to REQs and contracts, with dependencies. **Estimates belong to the tech team.** You may propose draft estimates from the code if asked, marked `Draft (Kiro)`, until the tech lead confirms each one. Never present a draft as confirmed.
- **§5 timeline:** start and end per unit, respecting dependencies. Compare the proposed finish with the Target date in `state.md`. If it's later, say so, and add `TRD timeline ends <date>, after target <date>: agree a date or cut scope, owner <tech lead> + <PM owner>` to Decisions needed in `state.md`.
- **§6:** answer the BRD's open questions marked for Engineering (BRD §10). Kiro doesn't edit the BRD, so tell the developer which questions were answered, and suggest they tell the PM.

### Saving

Follow "Before writing any file", "Documents" and "Change logs" in the conventions. That means: write access, catch-up check against `Change logs/.snapshots/TRD.md.txt`, open re-review flags, re-read, then write, log and snapshot.

- **First save:**
  - create `TRD.md` from the template, Version `0.1`, Status `Draft`, Based on `BRD v<x.y>` (plus `MOCKUPS v<x.y>` if step 4 is done), Tech lead from `state.md`;
  - create `Change logs/TRD changelog.md` (`File created`);
  - set step 6 to `In progress` (Owner = the tech lead), with Version and Based on;
  - follow the out-of-order rule if needed.
- **Each later session** that changes the TRD raises the version once (0.1 → 0.2; after approval 1.0 → 1.1). Update "Last updated". Refresh Based on if the BRD or mock-ups moved on and you've taken that into account.
- **Change log:** one row per section or ID changed (`C-02`, `UoW-04`, `§5 Timeline`), old → new, with the version bump.
- **state.md:**
  - update step 6's row and Next step;
  - **Planned finish** = the TRD's proposed finish, while tickets have no due dates;
  - log it in `state changelog.md`, refresh the snapshot, rebuild `goals-tracking.csv`.

### Updating

Check step 6's status first:
- **In progress / In review:** carry on. If it's In review, the tech lead may be reading an older version.
- **Done (approved):** changing an approved TRD needs re-approval. Confirm with the developer, then:
  - set Status `Draft`, clear "Approved by", raise the version;
  - set step 6 back to `In progress` with what changed as the Why;
  - **run the re-review rule**: stories, tickets, development and deployment get flagged if they're under way. Each gets a line naming the UoW, contract or section that changed.
- **Needs re-review:** update what the upstream change affects. That raises the version and refreshes Based on, and an approved TRD needs re-approval as above.

Unit-of-work and contract IDs never change and are never reused.

### Finish

Tell the developer:
- the file path, version and status;
- the sections written;
- requirement coverage (all covered, or which aren't);
- contracts still `Proposed`;
- `Draft (Kiro)` estimates still to confirm;
- the proposed finish against the target;
- the next step: `/aidlc-trd review`.

## Mode: review

Read-only until the developer asks for fixes or to send the TRD for sign-off. Run the catch-up check first.

Report each finding, with its section:
- **Complete:** no section is empty. Every active BRD requirement is in §1 with at least one unit of work.
- **Current:** Based on matches the current BRD (and mock-ups) version. If it doesn't, the TRD isn't ready.
- **Contracts:** every cross-team interaction has one. List those still `Proposed`. That's allowed for review, but they're risks.
- **Units of work:** each has a team or repo, REQs, an estimate and a timeline row. List estimates still `Draft (Kiro)`.
- **Timeline:** the proposed finish against the Target date.
- **BRD coverage:** every §6 edge case and §7 tracking event is handled in §3. Every BRD open question for Engineering is answered or listed in §6.
- **Names:** teams and repos match the names repos use in `/aidlc-init`.

End with **Ready for sign-off** or **Not ready**, with the blocking items.

When Ready, ask whether to send it for sign-off. On a yes:
- set Status `In review`;
- set step 6 to `In review`;
- set Next step to `TRD sign-off by <tech lead>`;
- log, snapshot and rebuild `goals-tracking.csv`.

## Mode: approve

Sign-off is by the **GoalID's tech lead only** (the Tech lead in `state.md`).

1. If `whoami` is the tech lead, ask them to confirm they approve. Otherwise, record it only if the developer says the tech lead approved, and record the tech lead's name and date as told. Never infer approval.
2. Run the catch-up check and re-read the TRD.
3. Fill "Approved by" and the §7 sign-off row. Set Status `Approved` and raise the version to the next whole number (0.x → 1.0, 1.x → 2.0).
4. Set step 6 to `Done` with that version, Why `Approved by <tech lead>`. Set Next step to `Write user stories (/aidlc-stories), owner <tech lead>`, or, for a re-approval, `Re-review stories and tickets after TRD v<x>`. Refresh Planned finish.
5. Log in `TRD changelog.md` and `state changelog.md`, refresh both snapshots, and rebuild `goals-tracking.csv`.

Approval doesn't run the re-review rule. The edits that led to it already did, when the version went up.
