---
name: chinese-discord-community
version: 1.0.0
description: Set up and operate a Chinese-language Discord community that actually survives cold start. Use when the user wants to create or fix a Chinese Discord server （中文社群/群）, configure free bots (Carl-bot, Arcane), design leveling and role systems, write announcements or recruiting copy in Chinese, or prevent DM scams and impersonation in their community.
---

# Chinese Discord Community Operations

English Discord setup guides are templates: make channels, add a bot.
They do not cover what actually kills Chinese-language communities —
DM scammers impersonating staff, paywalled bot features discovered
mid-setup, announcement copy that reads like a government notice or
an AI, and leveling systems that either spam or motivate nobody.
This skill encodes a field-tested setup.

## Workflow

1. **Scope first.** Community topic, expected size, public or
   invite-only, who moderates. A 50-person hobby group and a
   5,000-person finance group need different structures. Do not
   propose 30 channels for a cold start; empty rooms kill momentum.
   Start under 12 channels, split when a channel overflows.
2. **Draft the plan as JSON** (shape in `examples/plan.json`):
   channels, roles, leveling thresholds, safety settings. Run
   `python3 scripts/check_community_config.py plan.json` and fix
   every error before touching Discord.
3. **Bots, free-tier honest.** Use `references/bot-free-tier.md`.
   Never promise a feature without checking whether it is behind a
   paywall. Carl-bot for auto-role on join and welcome messages;
   Arcane (free) for leveling. If a step needs a paid tier, say so
   and offer the free workaround.
4. **Leveling that motivates quietly.** First reward at level 3–5
   (early win), then widening gaps. Role names with a joke or theme
   beat generic titles — progression should feel like an inside
   joke members want to earn. Level-up notifications only on
   role-granting levels, or routed to a quiet channel; never every
   level in main chat. XP cooldown at least 60s.
5. **Safety before launch, not after the first scam.**
   - Welcome message explicitly warns: staff never DM first; anyone
     DMing you about money, signals, or "internal channels" is a
     scammer. In Chinese finance and hobby communities this is the
     #1 trust killer.
   - Publish the "staff never DM first" policy where newcomers land.
   - Lock announcements to staff; restrict @everyone mentions.
   - Decide the raid response now: slowmode, verification level,
     who can flip them.
6. **Copy in a human register.** Announcements and recruiting posts:
   polished and a little cultured, but modern and readable — not
   classical Chinese, not corporate, not AI-flavored. Templates and
   before/after examples in `references/announcement-copy.md`. Read
   it aloud; if no human would say it, rewrite it.
7. **Launch checklist.** Walk `references/launch-checklist.md` with
   the owner: test join with an alt account, confirm auto-role and
   welcome fire, confirm a newcomer cannot post in announcements,
   confirm the scam warning is the first thing they see.

## Rules

- Never invent bot menu paths or free/paid boundaries. If unsure,
  say what to check in the dashboard instead of guessing confidently.
- Never help with engagement bait that breaks platform rules:
  no fake members, no mass DM recruiting, no self-bot automation.
- Recruiting copy must not promise returns, signals, or insider
  access for finance communities. Describe the community, not profits.
- Personal data from the owner's server (member lists, invite links,
  account IDs) stays out of anything publishable.
- When configuring via browser on the owner's account, confirm the
  plan first and stop instantly when told to stop.

See `references/` for bot free-tier facts, copy templates, the
anti-scam playbook, and the launch checklist.
