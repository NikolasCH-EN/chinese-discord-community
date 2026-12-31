#!/usr/bin/env python3
"""Validate a Chinese Discord community configuration plan.

Reads a JSON plan (channels, roles, leveling, safety settings) and
checks the mistakes that actually hurt new communities: level
thresholds that are not increasing, a welcome role nobody receives,
level-up spam left on, DM scams unaddressed, too many channels for
a cold-start server.

Usage:
    python3 check_community_config.py plan.json [--json]

Exit code 0 = no errors, 1 = errors found. Stdlib only.
See examples/plan.json for the expected shape.
"""
import argparse
import json
import sys
from pathlib import Path

ERROR, WARN, OK = "ERROR", "WARN", "OK"


def check(plan):
    findings = []

    def add(level, area, msg):
        findings.append((level, area, msg))

    channels = plan.get("channels", [])
    roles = plan.get("roles", [])
    leveling = plan.get("leveling", {})
    safety = plan.get("safety", {})
    members = plan.get("expected_members", 0)

    # --- channels ---
    names = [c.get("name", "") for c in channels]
    if len(names) != len(set(names)):
        add(ERROR, "channels", "duplicate channel names")
    if members and members < 200 and len(channels) > 12:
        add(WARN, "channels",
            f"{len(channels)} channels for ~{members} members; cold-start "
            "servers die of empty rooms — start under 12, split later")
    kinds = {c.get("kind") for c in channels}
    for needed, label in [("announcements", "announcements"),
                          ("chat", "main chat"),
                          ("rules", "rules/welcome")]:
        if needed not in kinds:
            add(WARN, "channels", f"no {label} channel planned")
    if "announcements" in kinds:
        ann = [c for c in channels if c.get("kind") == "announcements"]
        if any(c.get("everyone_can_post") for c in ann):
            add(ERROR, "channels",
                "announcements channel lets @everyone post; lock it to staff")

    # --- roles & leveling ---
    role_names = [r.get("name", "") for r in roles]
    if len(role_names) != len(set(role_names)):
        add(ERROR, "roles", "duplicate role names")
    auto = [r for r in roles if r.get("auto_on_join")]
    if not auto:
        add(WARN, "roles",
            "no role auto-assigned on join; newcomers should land with an "
            "identity (and the permissions that come with it)")
    thresholds = leveling.get("thresholds", [])
    levels = [t.get("level") for t in thresholds]
    if levels != sorted(levels) or len(levels) != len(set(levels)):
        add(ERROR, "leveling", "level thresholds must be strictly increasing")
    for t in thresholds:
        if t.get("role") and t["role"] not in role_names:
            add(ERROR, "leveling",
                f"level {t.get('level')} grants unknown role '{t['role']}'")
    if thresholds and min(levels) > 5:
        add(WARN, "leveling",
            "first reward after level 5; newcomers need an early win "
            "(level 3-5) or they churn before tasting progression")
    if leveling.get("level_up_notifications") == "every_level":
        add(WARN, "leveling",
            "level-up message every level = spam cannon; route to a quiet "
            "channel or only announce role-granting levels")
    if leveling.get("xp_cooldown_seconds", 60) < 30:
        add(WARN, "leveling",
            "XP cooldown under 30s invites message farming")

    # --- safety: the Chinese-community killer is DM scams ---
    if not safety.get("warn_newcomers_about_dm_scams"):
        add(ERROR, "safety",
            "no newcomer warning about DM scams; in Chinese finance/hobby "
            "communities the first DM a member gets is often a scammer "
            "impersonating staff — warn in the welcome message, explicitly")
    if not safety.get("staff_never_dm_first_policy"):
        add(WARN, "safety",
            "no 'staff never DM first' policy; publish it so members can "
            "spot impersonators instantly")
    if safety.get("allow_everyone_mention"):
        add(WARN, "safety",
            "@everyone mention open to all members; restrict to staff")
    if not safety.get("slowmode_on_raid_plan"):
        add(WARN, "safety",
            "no raid plan (slowmode / verification level); decide before "
            "you need it, not during")

    if not findings:
        add(OK, "plan", "no problems found")
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    findings = check(plan)
    errors = [f for f in findings if f[0] == ERROR]
    warns = [f for f in findings if f[0] == WARN]

    if args.json:
        print(json.dumps([{"level": l, "area": a, "message": m}
                          for l, a, m in findings], indent=2, ensure_ascii=False))
    else:
        print(f"Checking community plan: {plan.get('name', '(unnamed)')}\n")
        for level, area, msg in findings:
            print(f"[{level:5}] {area:10} {msg}")
        score = max(0, 100 - 25 * len(errors) - 5 * len(warns))
        print(f"\nScore: {score}/100  ({len(errors)} errors, {len(warns)} warnings)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
