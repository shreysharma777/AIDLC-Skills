#!/usr/bin/env python3
"""AIDLC session-start summary for Kiro.

Run by the SessionStart hook in .kiro/hooks/aidlc.json, from the repo root. Whatever it prints
is added to Kiro's context. It only READS files (never writes) and always exits 0, so a
broken pod link never blocks a session.

Prints: the active GoalID for the current branch, its step table summary, re-review flags,
"Based on" versions that are out of date, a stale BRD.md export, blockers, and tickets for
this repo that changed in the tracking sheet since the last sync.
"""
import csv
import datetime
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.getcwd()
CONF_PATH = os.path.join(ROOT, ".kiro", "aidlc.local.json")
# Step number -> file token used in "Based on" (see CONVENTIONS.md, "Versions and Based on")
TOKENS = {1: "GOAL", 2: "DISCOVERY", 3: "BRD", 4: "MOCKUPS", 6: "TRD", 7: "USER-STORIES"}
ACTIVE = {"In progress", "In review", "Done"}


def out(line=""):
    print(line)


def branch():
    """Current branch name. symbolic-ref also works on a new branch with no commits yet;
    on a detached HEAD it fails and we return None (the "*" default GoalID then applies)."""
    try:
        r = subprocess.run(["git", "symbolic-ref", "--short", "-q", "HEAD"], capture_output=True, text=True, timeout=5)
        return r.stdout.strip() or None
    except Exception:
        return None


def cells(line):
    """Cells of a Markdown table row, stripped. Works with empty cells written as | | or |  |."""
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return None
    return [c.strip() for c in line[1:-1].split("|")]


def header(text):
    out = {}
    for line in text.split("## Steps")[0].splitlines():
        c = cells(line)
        if c and len(c) == 2 and c[0] and not set(c[0]) <= set("-: "):
            out[c[0]] = c[1].strip("`")
    return out


def steps(text):
    rows = {}
    if "## Steps" not in text:
        return rows
    for line in text.split("## Steps", 1)[1].split("\n## ", 1)[0].splitlines():
        c = cells(line)
        if c and len(c) == 7 and c[0].isdigit():
            rows[int(c[0])] = {"step": c[1], "status": c[2], "version": c[3], "based": c[4], "owner": c[5]}
    return rows


def section(text, name):
    if f"## {name}\n" not in text:
        return []
    body = text.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0].strip()
    return [] if body in ("", "None") else [l for l in body.splitlines() if l.strip()]


def parse_date(s):
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d", "%d/%m/%Y %H:%M", "%d/%m/%Y"):
        try:
            return datetime.datetime.strptime(s.strip(), fmt)
        except (ValueError, AttributeError):
            pass
    return None


def main():
    if not os.path.exists(CONF_PATH):
        out("AIDLC: this repo isn't linked to a pod on this machine yet. Run /aidlc-init before any AIDLC work.")
        return
    try:
        conf = json.load(open(CONF_PATH, encoding="utf-8"))
    except Exception as e:
        out(f"AIDLC: can't read .kiro/aidlc.local.json ({e}). Run /aidlc-init to repair it.")
        return

    pod = os.path.join(ROOT, ".aidlc", "pod") if conf.get("pod_access", "link") == "link" else conf.get("pod_path", "")
    br = branch()
    active = (conf.get("active") or {}).get(br) or (conf.get("active") or {}).get("*")
    out(f"AIDLC session start · repo `{conf.get('repo', '?')}` · branch `{br}`")
    if not os.path.isdir(pod):
        out(f"⚠ The pod folder isn't reachable at {pod}. Is OneDrive running and synced? If the link is broken, run /aidlc-init.")
        return
    if not active:
        out("No active GoalID for this branch. Ask the developer to pick one with /aidlc-goal before AIDLC work.")
        return

    gdir = os.path.join(pod, *active.split("/"))
    state_path = os.path.join(gdir, "state.md")
    if not os.path.exists(state_path):
        out(f"⚠ Active GoalID `{active}` has no state.md at {gdir}. It may have been moved or renamed; run /aidlc-goal.")
        return
    text = open(state_path, encoding="utf-8").read()
    h, rows = header(text), steps(text)
    if not rows:
        out(f"⚠ `{active}`/state.md is in the old format (no Steps table). Ask the PM to run /goal status in Claude to convert it.")
        return

    out(f"Active GoalID: **{h.get('GoalID', active)}**: {h.get('Title', '')}")
    out(f"Status {h.get('Status', '?')} · current step {h.get('Current step', '?')} · tech lead {h.get('Tech lead', '?')} · "
        f"tickets {h.get('Tickets', '?')} · target {h.get('Target date', '?')} · planned finish {h.get('Planned finish', '?')}")
    out("Steps: " + " · ".join(f"{n} {r['step']}: {r['status']}{(' ' + r['version']) if r['version'] else ''}"
                              for n, r in sorted(rows.items())))

    rr = section(text, "Re-review")
    if rr:
        out("\n⚠ NEEDS RE-REVIEW (tell the developer before working on these steps):")
        for l in rr:
            out("  " + l.lstrip("- "))

    # Based on versions older than current upstream versions (and not already flagged)
    current = {TOKENS[n]: rows[n]["version"] for n in TOKENS if n in rows and rows[n]["version"]}
    stale = []
    for n, r in sorted(rows.items()):
        if r["status"] in ACTIVE and r["based"] not in ("", "—"):
            for part in r["based"].split(","):
                tok, _, ver = part.strip().partition(" ")
                if tok in current and ver and current[tok] != ver:
                    stale.append(f"step {n} {r['step']} is based on {tok} {ver}, now {current[tok]}")
    if stale:
        out("\n⚠ Out of date but not flagged yet (treat as Needs re-review):")
        for s in stale:
            out("  " + s)

    # BRD.md export freshness
    brd_md = os.path.join(gdir, "BRD.md")
    if 3 in rows and rows[3]["version"]:
        if not os.path.exists(brd_md):
            out(f"\n⚠ No BRD.md export yet (BRD is {rows[3]['version']}). Ask the PM to run /brd or /goal status in Claude.")
        else:
            m = re.search(r"^\|\s*Version\s*\|\s*([^|]+?)\s*\|\s*$", open(brd_md, encoding="utf-8").read(), re.M)
            if m and "v" + m[1].strip().lstrip("v") != rows[3]["version"]:
                out(f"\n⚠ BRD.md is v{m[1].strip().lstrip('v')} but the BRD is {rows[3]['version']}. The export is out of date; ask the PM to refresh it.")

    blockers = section(text, "Blockers")
    if blockers:
        out("\nBlockers: " + "; ".join(b.lstrip("- ") for b in blockers))

    # Tracking sheet: lock, conflict copies, this repo's tickets changed since last sync
    sheet = os.path.join(gdir, "tracking-sheet.csv")
    if os.path.exists(os.path.join(gdir, "~$tracking-sheet.csv")):
        out("\nNote: tracking-sheet.csv is open in Excel on this machine. Writes to it will be skipped until it's closed.")
    conflicts = [os.path.basename(p) for p in glob.glob(os.path.join(gdir, "tracking-sheet*.csv")) if os.path.basename(p) != "tracking-sheet.csv"]
    if conflicts:
        out(f"\n⚠ OneDrive conflict copies of the tracking sheet: {', '.join(conflicts)}. Merge with /aidlc-tickets sync.")
    if os.path.exists(sheet):
        try:
            tickets = [t for t in csv.DictReader(open(sheet, encoding="utf-8-sig")) if t.get("repo", "") == conf.get("repo")]
        except Exception as e:
            tickets = []
            out(f"\n⚠ Couldn't read tracking-sheet.csv: {e}")
        if tickets:
            gid = h.get("GoalID", active.split("/")[-1])
            last = parse_date((conf.get("last_sync") or {}).get(gid, ""))
            changed = [t["task_id"] for t in tickets if last and (parse_date(t.get("updated_at", "")) or last) > last]
            open_ = [t for t in tickets if t.get("status") != "Done"]
            out(f"\nThis repo's tickets: {len(tickets) - len(open_)} / {len(tickets)} done.")
            if not last:
                out("Never synced on this machine. Run /aidlc-tickets sync.")
            elif changed:
                out(f"Changed in the sheet since your last sync ({len(changed)}): {', '.join(changed[:10])}{' …' if len(changed) > 10 else ''}. Run /aidlc-tickets sync.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never block a session
        print(f"AIDLC session start failed: {e}. Run /aidlc-init to check the setup.")
    sys.exit(0)
