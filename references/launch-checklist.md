# Launch checklist

## Structure
- [ ] Under 12 channels for cold start; announcements / rules / chat exist
- [ ] Announcements locked to staff; @everyone restricted
- [ ] Role hierarchy correct; bot roles above the roles they grant

## Bots
- [ ] Carl-bot auto-role fires on join (tested with alt account)
- [ ] Welcome message fires and contains the DM-scam warning
- [ ] Arcane thresholds grant the intended roles
- [ ] Level-up notifications quiet (role levels only / side channel)
- [ ] XP cooldown ≥ 60s

## Safety
- [ ] "Staff never DM first" policy pinned for newcomers
- [ ] Report path published
- [ ] Raid response decided (slowmode, verification, who flips them)

## Copy
- [ ] Welcome, rules, recruiting post read aloud — human register
- [ ] No profit/signal promises in finance recruiting copy
- [ ] One call to action per post

## Plan validation
- [ ] `python3 scripts/check_community_config.py plan.json` → no errors
