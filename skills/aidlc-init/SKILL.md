---
name: aidlc-init
description: Set up or refresh this code repo for our AIDLC - link it to the pod's OneDrive-synced SharePoint folder (the GoalID folders with GOAL, BRD, TRD, stories, tracking sheet and state), add the AIDLC steering, hooks and shared conventions, check Kiro can read the pod, and pick the first GoalID to work on. Use this the first time a developer works on AIDLC work in a repo, when the session-start message says the repo isn't linked or the pod isn't reachable, after updating the dev-skills, or when someone asks to "init AIDLC", "connect this repo to the PM folder" or "set up kiro for the goal".
metadata:
  part-of: dev-skills-aidlc
  conventions-version: "2"
---

# AIDLC init

Our lifecycle (AIDLC) has ten steps: **1 Goal → 2 Discovery → 3 PRD (BRD) → 4 UI mock-ups → 5 Handover** (PM, in Claude) **→ 6 TRD → 7 User stories → 8 Tickets → 9 Development → 10 Deployment** (tech, in Kiro). Every GoalID's folder in the pod's SharePoint library is the thread that connects them.

This skill runs **once per repo, per developer**. It links the repo to that folder, so Kiro can read and write the GoalID files, and installs the rules and hooks the other `/aidlc-*` skills rely on. Run it again any time to refresh or repair; it never loses your link or active GoalID.

The files this skill installs are in its own folder (`~/.kiro/skills/aidlc-init/`):
- `references/kit/aidlc.md`
- `references/kit/hooks/aidlc.json`
- `references/kit/session_start.py`
- `references/CONVENTIONS.md`

**Show progress.** Before you start, lay out the steps below as a task list and tick each one off as you finish it.

## 1. Check the basics

- **Repo:** run `git rev-parse --show-toplevel`. If this isn't a git repo, stop and say so. Work from the repo root.
- **Who:** run `whoami` (on Windows, drop the `DOMAIN\` part).
- **OS:** macOS/Linux use a symlink, Windows uses a directory junction.
- **python3:** run `python3 --version`. If it's missing, say the session-start hook won't run until it's installed, and carry on.
- **Already set up?** If `.kiro/aidlc.local.json` exists, this is a **refresh**: read it, skip to step 5 (refresh the committed files), then do steps 7–8. Don't ask for the pod again unless the link is broken.

## 2. Find the pod folder

The pod folder is the SharePoint library synced by OneDrive. It contains Goal folders, and each of those has a `goals-tracking.csv` and GoalID folders with a `state.md`.

- **Suggest candidates.**
  - **macOS:** look under `~/Library/CloudStorage/` (folders named `OneDrive-…`, including shared libraries) for folders up to four levels deep that contain a sub-folder with `goals-tracking.csv`.
  - **Windows:** look under `%USERPROFILE%`, in folders named `OneDrive - …` or named after the organisation.
- **Show** what you found (pod path and its Goal folders), and **ask the developer to confirm** or give the path. Never guess silently: linking the wrong library would send AIDLC writes to the wrong place.
- **Check** that the chosen folder contains at least one Goal folder with `goals-tracking.csv`. If none: either the PM hasn't created a Goal yet, or this isn't the pod. Say which, and stop.

## 3. Name this repo

The TRD, stories and tickets name the repo (or team) that does each piece of work, and this repo's tickets are found by that name.
- Default to the git remote's repo name (`git remote get-url origin`, last path part without `.git`), or the folder name.
- Ask the developer to confirm it. It must match how the tech lead names this repo in TRDs.

## 4. Link the pod

- **Create the link** at `.aidlc/pod`:
  - macOS/Linux: `mkdir -p .aidlc && ln -s "<pod path>" .aidlc/pod`
  - Windows: `mkdir .aidlc` then `mklink /J .aidlc\pod "<pod path>"`
- If `.aidlc/pod` already exists and points somewhere else, show where, and ask before replacing it. Never delete anything inside it: it's the real pod.
- **Keep it out of git without hiding it from Kiro.** Add these two lines to `.git/info/exclude`, if they're missing:
  ```
  .aidlc/
  .kiro/aidlc.local.json
  ```
  Use `.git/info/exclude`, **not** `.gitignore`. Git ignores both, but Kiro's file-reference rules follow ignore files, and the exclude file is less likely to hide the pod from Kiro.
- If the repo's `.gitignore` ignores `.kiro/` as a whole, warn that the shared steering and hooks won't be committed for the team, and ask whether to add `!.kiro/steering/aidlc*.md`, `!.kiro/hooks/aidlc.json` and `!.kiro/aidlc/` exceptions.

## 5. Install or refresh the committed files

Copy from this skill's `references/` into the repo:

| From | To |
|---|---|
| `references/kit/aidlc.md` | `.kiro/steering/aidlc.md` |
| `references/CONVENTIONS.md` | `.kiro/steering/aidlc-conventions.md`, with front matter `inclusion: manual` added at the very top (`---` / `inclusion: manual` / `---`) |
| `references/state-template.md` | `.kiro/aidlc/state-template.md` |
| `references/kit/hooks/aidlc.json` | `.kiro/hooks/aidlc.json` |
| `references/kit/session_start.py` | `.kiro/aidlc/session_start.py` |

- On Windows, change `python3` to `python` in the hook command if `python3` isn't on the path.
- **On a refresh**, if a target exists and differs from the kit, show the difference and ask before overwriting. A teammate may have changed it on purpose, and these files are shared through git.
- Don't touch other files in `.kiro/`.

## 6. Write the local config

`.kiro/aidlc.local.json` (local only):

```json
{
  "conventions_version": 2,
  "pod_path": "<absolute pod path>",
  "pod_access": "link",
  "repo": "<repo name from step 3>",
  "active": {},
  "last_sync": {}
}
```

## 7. Check Kiro can see the pod

This is the important check. Use **your own file tools**, not the shell:
1. list `.aidlc/pod/`;
2. read one Goal's `goals-tracking.csv` through it.

- **Works:** carry on.
- **Fails, but `ls .aidlc/pod/` works in the shell:** Kiro is hiding the link. Fall back to a **multi-root workspace**:
  1. tell the developer to add the pod folder to this Kiro workspace (File → Add Folder to Workspace → the pod path);
  2. once they say it's done, set `"pod_access": "workspace"` in the local config;
  3. retry the check on `<pod path>/<Goal>/goals-tracking.csv`.

  From then on, every AIDLC skill uses `<pod_path>/…` instead of `.aidlc/pod/…`. Keep the link anyway: it's harmless.
- **Fails in the shell too:** OneDrive isn't syncing or the path is wrong. Say so, and stop.

## 8. Pick the GoalID and finish

1. **List the GoalIDs** in the pod: Goal, GoalID, title, current step, tech lead. Mark the ones where the developer is the tech lead or already has tickets in this repo.
2. **Ask which one** to work on. Set it in `active` for the current branch (`git symbolic-ref --short HEAD`; on a detached HEAD, use `"*"`). If the developer wants it for every branch, also set it under `"*"`. They can change it any time with `/aidlc-goal`.
3. **Run `python3 .kiro/aidlc/session_start.py`** and show its output. That's what Kiro will see at the start of each session.
4. **Tell the developer:**
   - what to **commit**: `.kiro/steering/aidlc.md`, `.kiro/steering/aidlc-conventions.md`, `.kiro/hooks/aidlc.json`, `.kiro/aidlc/`;
   - what stays **local**: `.aidlc/`, `.kiro/aidlc.local.json`;
   - the **next step**, based on the GoalID's current step: `/aidlc-trd` if step 6 is next, `/aidlc-stories` for 7, `/aidlc-tickets` for 8, or `/aidlc-goal` to see the full status. Mention any re-review flags first.
