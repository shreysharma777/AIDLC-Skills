# AIDLC Skills

Five Kiro skills for the tech half of our AIDLC (AI development lifecycle): they take a GoalID from handover to development, reading and writing the same pod folder as the PM skills in Claude.

## Install in Kiro (one skill at a time)

1. Click the Kiro ghost icon in the left sidebar, then **+** next to **Agent Steering & Skills**.
2. Choose **Global agent skills**.
3. Choose **Import skill from a repository URL** and paste one URL from the table below.
4. Repeat for all five.

| Skill | What it does | Import URL |
|---|---|---|
| `aidlc-init` | Once per repo: links it to the pod folder, adds AIDLC steering, hooks and conventions | `https://github.com/shreysharma777/AIDLC-Skills/tree/main/skills/aidlc-init` |
| `aidlc-goal` | Picks or switches the active GoalID; shows steps, flags and tickets | `https://github.com/shreysharma777/AIDLC-Skills/tree/main/skills/aidlc-goal` |
| `aidlc-trd` | Writes, reviews and approves `TRD.md` (step 6) | `https://github.com/shreysharma777/AIDLC-Skills/tree/main/skills/aidlc-trd` |
| `aidlc-stories` | Writes and reviews `USER-STORIES.md` (step 7) | `https://github.com/shreysharma777/AIDLC-Skills/tree/main/skills/aidlc-stories` |
| `aidlc-tickets` | Creates tickets (step 8) and builds the repo's Kiro spec | `https://github.com/shreysharma777/AIDLC-Skills/tree/main/skills/aidlc-tickets` |

Check: type `/` in Kiro chat and look for `/aidlc-init`. Then run `/aidlc-init` once in each repo you work on.

To update a skill, import it again from the same URL.
