# TRD.md template

File: `<Pod>/<Goal name>/<GoalID>/TRD.md`. Step 6, written in Kiro by `/aidlc-trd`.

There is **one TRD per GoalID**, shared by every team and repo that works on it. It says how the tech team will deliver the BRD's requirements:
- the **contracts across teams**;
- the **overall design**;
- the **units of work**;
- a **proposed timeline**.

User stories (step 7) are written from its units of work, so keep their IDs stable.

Keep the header labels, section names and table columns exactly as written, because the skills and the session-start script read them. Versions and "Based on" follow the conventions (`.kiro/steering/aidlc-conventions.md`).

---

```markdown
# <GoalID title>: TRD

| | |
|---|---|
| Document | TRD |
| GoalID | `<GoalID>` |
| Version | 0.1 |
| Status | Draft / In review / Approved |
| Based on | BRD v<x.y>, MOCKUPS v<x.y> (if step 4 is done) |
| Tech lead | <whoami username> |
| Teams / repos | <team: repo, repo; team: repo> |
| Approved by | <tech lead (YYYY-MM-DD); blank until sign-off> |
| Last updated | <YYYY-MM-DD> |

## 1. Overview
How the design meets the BRD, in a few paragraphs: the approach, which teams and repos are involved, and what changes for the user (from BRD §4 User Journey).

**Requirement coverage**

| REQ | Requirement (short) | Priority | Units of work | Notes |
|---|---|---|---|---|
| REQ-01 | <from BRD §5> | Must | UoW-01, UoW-03 | |

Every active requirement in `BRD.md` appears here. A requirement the TRD can't meet is called out in Notes and in §6.

## 2. Contracts across teams
Every interaction that crosses a team or repo boundary: APIs, events, shared data, files.

| ID | Contract | Type | Provider (team / repo) | Consumers (team / repo) | Status | Agreed by |
|---|---|---|---|---|---|---|
| C-01 | <e.g. Pay-later eligibility check> | API / Event / Data / File | <team / repo> | <team / repo> | Proposed / Agreed | <consumer lead (YYYY-MM-DD)> |

### C-01 <name>
- **Interface:** <endpoint and method, event topic, table or file>
- **Request / payload:** <fields, types, required or optional>
- **Response / result:** <fields, error cases and codes>
- **Behaviour:** <timeouts, retries, idempotency, ordering, limits>
- **Versioning and rollout:** <how changes are introduced without breaking consumers>
- **Owner:** <team, person>

## 3. Overall design
- **Components:** what's added or changed in each repo, and why.
- **Flows:** the main sequences, step by step or as a diagram (put diagram files in `Artifacts/` and name them here).
- **Data:** new or changed data, ownership, retention.
- **Edge cases:** how each BRD §6 edge case is handled (by edge case and REQ).
- **Tracking events:** how each BRD §7 event is produced (where it fires, which component).
- **Security, privacy and compliance:** anything the BRD's rules (§9) require.
- **Non-functional:** performance, availability, observability, rollout and fallback.

## 4. Units of work

| UoW | Title | Team / repo | REQs | Contracts | Depends on | Estimate (days) | Estimate status |
|---|---|---|---|---|---|---|---|
| UoW-01 | <title> | <team / repo> | REQ-01 | C-01 | — | <n> | Draft (Kiro) / Confirmed |

- A unit of work is one piece of work for one team or repo, small enough to plan (usually 1–10 days).
- Estimates are the tech team's. Estimates Kiro proposes stay `Draft (Kiro)` until the tech lead confirms them.
- A dropped unit keeps its ID and gets `Dropped: <why>` in its Title.

## 5. Proposed timeline

| UoW | Team / repo | Start | End | Notes |
|---|---|---|---|---|
| UoW-01 | | <YYYY-MM-DD> | <YYYY-MM-DD> | <dependencies, holidays, shared people> |

**Proposed finish:** <latest End> · **Target date** (from state.md): <YYYY-MM-DD> · <On time / N days late>

## 6. Risks and open questions

**Risks**

| Risk | Impact | Likelihood | Mitigation | Owner |
|---|---|---|---|---|

**Answers to the BRD's open questions for engineering**

| Question (BRD §10) | Answer | By |
|---|---|---|

**Open questions**

| Question | For | Owner | Answer |
|---|---|---|---|

## 7. Sign-off

| Approver | Role | Date | Decision |
|---|---|---|---|
| <tech lead> | Tech lead | | |
```
