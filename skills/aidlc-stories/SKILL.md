---
name: aidlc-stories
description: Write and review a GoalID's user stories (USER-STORIES.md in the pod's GoalID folder, AIDLC step 7) in Kiro - break the approved TRD's units of work into small user stories, one repo each, linked to BRD requirements, contracts and mock-up screens, with EARS acceptance criteria, edge cases and tracking events, plus a coverage check. Use this whenever a developer or tech lead wants to write, split or update user stories for a goal, turn the TRD into stories, write acceptance criteria, respond to a TRD or BRD change that flagged the stories for re-review, or mark the stories done, even if they say "break this down" or "requirements for the devs".
metadata:
  part-of: dev-skills-aidlc
  conventions-version: "2"
---

# AIDLC stories

The AIDLC has ten steps: 1 Goal · 2 Discovery · 3 PRD (BRD) · 4 UI mock-ups · 5 Handover (PM, in Claude) · 6 TRD · **7 User stories** · 8 Tickets · 9 Development · 10 Deployment (tech, in Kiro).

User stories break the TRD's units of work into pieces a developer can pick up, each with acceptance criteria that can be tested. They're the bridge to tickets (step 8) and to each repo's Kiro spec, so every story says which repo does it, and its acceptance criteria are in EARS, the notation Kiro specs use.

Template: `references/user-stories-template.md` in this skill's folder (`~/.kiro/skills/aidlc-stories/`).

**Before you start:**
- **Read `.kiro/steering/aidlc-conventions.md`** with your file tools. If it's missing, run `/aidlc-init` first.
- **Find the active GoalID's folder** from `.kiro/aidlc.local.json` (see `.kiro/steering/aidlc.md`). If there's no active GoalID for this branch, ask the developer to pick one (`/aidlc-goal switch`).
- **Read `state.md`:** the step table, re-review flags and tech lead.
- **Lay out the mode's steps as a task list** and tick them off as you go.

## Pick the mode

| The developer wants to... | Mode |
|---|---|
| Write the stories, or change some (the default) | `write` |
| Check the stories are complete and mark step 7 done | `review` |

## Mode: write

### 1. Check the inputs

- **TRD:** read `TRD.md`. Step 6 should be `Done` (approved). If it isn't, follow the out-of-order rule: warn that stories written from a draft TRD will be flagged when it changes, ask, and record it.
- **BRD:** read `BRD.md` (requirements §5, edge cases §6, tracking events §7). Check its Version against step 3 in `state.md`, as in `/aidlc-trd`.
- **Mock-ups:** read `MOCKUPS.md` if present. Screens map to requirements.
- **Re-review:** if step 7 is `Needs re-review`, show what changed upstream. For a TRD change, read `Change logs/TRD changelog.md` for the exact UoWs and contracts. Update only the affected stories, or, if none are affected, use `/aidlc-goal still-valid`.

### 2. Draft the stories

Work unit by unit, in TRD §4 order:
- **One unit of work, one repo per story.** If something spans two repos, it's two stories, joined by the contract between them.
- **Small:** a story should fit in a few days of one developer's work. Split anything bigger.
- **Story line:** "As a <user or system>, I want … so that …". For back-end work the "user" can be a system or team (e.g. "As the checkout service").
- **Acceptance criteria in EARS:** `WHEN … THE SYSTEM SHALL …`, `IF … THEN THE SYSTEM SHALL …`, and so on. Each one is testable and observable. Take them from the BRD's acceptance column, the TRD's contracts and design, and the mock-ups. Don't invent behaviour that isn't in those. If something's missing, ask, or note it as a question.
- **Links:** REQ, UoW, repo (exactly as the TRD names it), contracts, screens.
- **Edge cases and tracking:** every BRD §6 edge case and §7 event belongs to at least one story.
- **IDs:** `US-01`, `US-02`, … in order. They never change and are never reused. A dropped story's Status becomes `Dropped` (with why in Notes), because tickets may already point to it.

Show the summary table and the coverage check first (every UoW and every active REQ has a story). Then show the full stories, unit by unit, for confirmation.

### Saving

Follow "Before writing any file", "Documents" and "Change logs" in the conventions. That means: write access, catch-up check against `Change logs/.snapshots/USER-STORIES.md.txt`, open re-review flags, re-read, then write, log and snapshot.

- **First save:**
  - create `USER-STORIES.md` from the template, Version `0.1`, Status `Draft`, Based on `TRD v<x.y>, BRD v<x.y>`, Owner = tech lead;
  - create `Change logs/USER-STORIES changelog.md` (`File created`);
  - set step 7 to `In progress`, with Version and Based on.
- **Each later session** that changes stories raises the version once. Update "Last updated" and Based on.
- **Change log:** one row per story added, changed or dropped (Section = `US-07`), with old → new and the version bump.
- **state.md:** update step 7's row and Next step, log, snapshot, and rebuild `goals-tracking.csv`.

### Updating after step 7 is Done

Raise the version, set Status `Draft` and step 7 `In progress`, with what changed as the Why. Then **run the re-review rule**: tickets, development and deployment get flagged if they're under way. Each gets a line naming the stories that changed. Tell the developer that every repo with tickets for those stories needs to re-sync (`/aidlc-tickets sync`).

### Finish

Tell the developer:
- the file path, version and status;
- the number of stories per repo;
- any coverage gaps;
- open questions;
- the next step: `/aidlc-stories review`, then `/aidlc-tickets`.

## Mode: review

Read-only until the developer asks for fixes or to mark the stories done. Run the catch-up check first.

Report each finding with its story:
- **Coverage:** every TRD unit of work and every active BRD requirement has at least one active story. Every BRD §6 edge case and §7 event is in a story.
- **Shape:** each story has one repo, a story line, at least one EARS acceptance criterion, and its links. No story spans repos.
- **Consistent:** repos match the TRD's names; REQ, UoW, contract and screen IDs exist; no ID is duplicated or reused.
- **Current:** Based on matches the current TRD and BRD versions.

End with **Ready** or **Not ready**, with the blocking items.

When Ready, ask the developer whether the tech lead accepts the stories as done. Stories need no formal sign-off, but the tech lead owns them. On a yes:
- set Status `Done`, and raise the version to the next whole number;
- set step 7 to `Done`, Why `Accepted by <tech lead>`;
- set Next step to `Create tickets (/aidlc-tickets) in each repo, owner <tech lead>`;
- log, snapshot and rebuild `goals-tracking.csv`.
