<p align="center">
  <img src="assets/banner.svg" alt="中文 Discord 社群运营 — Chinese Discord Community Operations" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
  <img src="https://img.shields.io/badge/version-1.1.0-green" alt="version 1.1.0">
  <img src="https://img.shields.io/badge/python-stdlib%20only-yellow" alt="Python stdlib only">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Codex%20%7C%20Cursor-purple" alt="works with Claude Code, Codex, Cursor">
</p>

# chinese-discord-community

**An Agent Skill for setting up and operating a Chinese-language Discord community that actually survives cold start.**

English Discord setup guides are templates: make some channels, add a bot, done. They don't cover what actually kills Chinese-language communities:

- **DM scammers impersonating staff** — the first private message a new member gets is "老师带单 / 内部频道", and one victim story ends your community's trust;
- **paywalled bot features** discovered mid-setup, after you've designed around them;
- **announcement copy** that reads like a government notice, classical Chinese, or obvious AI;
- **leveling systems** that either spam the main channel or motivate nobody;
- **30 empty channels** for 50 members, so the server feels dead on arrival.

This skill encodes a field-tested setup: free-tier-honest bots, quiet leveling, human-register Chinese copy, and anti-scam procedure *before* launch.

---

## How it works

<p align="center">
  <img src="assets/flow.svg" alt="Plan, bots, leveling, safety, launch" width="92%">
</p>

| Stage | What the agent does |
|---|---|
| **Plan** | Scopes topic/size/moderation, drafts channels + roles + leveling + safety as JSON, validates it with the bundled checker |
| **Bots** | Carl-bot auto-role & welcome, Arcane free leveling — with explicit free/paid boundaries, no invented menu paths |
| **Leveling** | First reward at level 3–5, widening gaps, themed role names, notifications only on role-granting levels |
| **Safety** | "Staff never DM first" policy in the welcome message, locked announcements, raid response decided in advance |
| **Launch** | Alt-account test: auto-role fires, scam warning is first thing seen, newcomers can't post in announcements |

## Quick start

Install the folder wherever your agent loads skills, then ask:

> "我想建个中文美股 Discord 群，帮我规划一下。"
> "帮我写个招募公告，别太 AI 腔，也别承诺收益。"
> "群里有人冒充管理员私信新人，怎么办？"

### Validate a community plan standalone

```bash
python3 scripts/check_community_config.py examples/plan.json
```

```text
Checking community plan: example-community

[OK   ] plan       no problems found

Score: 100/100  (0 errors, 0 warnings)
```

The checker catches duplicate channels/roles, non-increasing level thresholds, rewards pointing at unknown roles, announcements open to @everyone, level-up spam, XP farming cooldowns, and — as a hard error — a missing newcomer DM-scam warning. Exit code `1` on errors, CI-friendly.

## What's inside

```text
chinese-discord-community/
├── SKILL.md                            # workflow + rules
├── README.md                           # you are here
├── LICENSE                             # MIT
├── assets/
│   ├── banner.svg
│   └── flow.svg
├── scripts/
│   └── check_community_config.py       # plan validator, stdlib only
├── references/
│   ├── bot-free-tier.md                # Carl-bot / Arcane / MEE6 reality
│   ├── announcement-copy.md            # 公告/招募 templates, before-after
│   ├── anti-scam-playbook.md           # 防私信诈骗 procedure
│   └── launch-checklist.md             # pre-launch verification
├── examples/
│   └── plan.json                       # a valid community plan
└── evals/
    └── test-prompts.md                 # fresh-agent test prompts
```

## Principles

- **Safety before launch, not after the first scam.** The welcome message is a security surface.
- **Free-tier honest.** Never design around a bot feature without checking the paywall.
- **Honest recruiting.** For finance communities especially: describe the community, never promise returns or signals. What the group does *not* do is the trust signal.
- **Human register.** Polished, a little cultured, modern and readable. If no human would say it aloud, rewrite it.
- **Small start.** Under 12 channels until overflow forces a split. Empty rooms kill momentum.

## New in 1.1.0

Four new references: `telegram-variant.md`,
`moderation-planner.md` (timezone coverage for global members),
`event-cadence.md` （盘前复盘/周末活动 templates with reminder copy),
and `health-metrics.md` (what to watch in the first 90 days).

## Roadmap

- [x] Telegram variant of the playbook
- [x] Moderation shift / timezone coverage planner for global members
- [x] Event cadence templates （盘前复盘、周末活动） with reminder copy
- [x] Member health metrics: what to watch in the first 90 days

## Contributing

Field reports welcome — especially new scam patterns and bot free-tier changes. If a community died on you, that story is a check waiting to be written.

## License

MIT © NikolasCH-EN
