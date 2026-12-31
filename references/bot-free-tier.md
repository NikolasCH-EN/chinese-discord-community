# Bot free-tier reality check

Bot pricing changes; verify in the dashboard before promising a
feature. As field-tested:

## Carl-bot (free tier covers the essentials)
- Auto-role on join: yes — the newcomer identity backbone.
- Welcome messages: yes.
- Reaction roles: yes, with limits.
- Logging: basic.
- Gotcha: some welcome/DM customization and advanced automations
  sit behind premium. Design around the free path first; upgrade
  only when a specific limit actually bites.

## Arcane (free leveling)
- XP leveling with role rewards at thresholds: yes on free.
- Leaderboard: yes.
- Gotcha: level-up announcements default to chatty. Set them to
  role-granting levels only, or a dedicated quiet channel, before
  launch — retrofitting after members complain is worse.
- XP cooldown: set 60s or more to blunt message farming.

## MEE6 warning
MEE6's useful leveling customization is heavily paywalled and its
free tier pushes upsells into your server. For a new community,
Carl-bot + Arcane free covers auto-role, welcome, and leveling
without a bill. Mention MEE6 only if the owner already uses it.

## Setup order that works
1. Roles first (hierarchy matters; bot role must sit above the
   roles it grants).
2. Carl-bot auto-role + welcome, test with an alt account.
3. Arcane leveling thresholds mapped to roles.
4. Permissions sweep: announcements locked, @everyone restricted.
5. Only then invite anyone.
