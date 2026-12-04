---
name: bot-routine-defaults
description: >-
  Use before you create or change any Grok Bot, routine, or trigger, before you
  start a bot-to-bot exchange, and whenever usage or cost comes up. Ten default
  rules for saving usage, based on the official Grok Bot guides.
---
# Bot and routine defaults

Defaults for anyone who runs scheduled or event-driven bots. Change them to fit your own setup. Rules marked (guide) restate advice from the official Grok Bot guides; check the current guides before relying on a number.

1. Prefer events over polling. If the thing you wait for has a trigger (Slack, GitHub, Teams, Linear, Sentry, PagerDuty, an inbox email, a webhook), use the trigger instead of a schedule. A routine that runs every 15 minutes runs 96 times a day (guide). Use a schedule only for work that is truly time-based or has a deadline.
2. When a schedule is needed, pick the coarsest cadence that still delivers the value, run it on working days within your normal working hours, and let the start time float. Use an exact time only when the minute matters. "Ready by 9" means start earlier with a flexible window and zero lateness.
3. Create a new routine disabled unless the owner said to turn it on. A routine stays silent when nothing is new (guide).
4. One bot, one job. Reuse an existing bot first. Create a new bot only when nothing fits and the owner agrees (guide).
5. Anything outgoing (send, post, pay, publish) stays a draft until the owner says yes.
6. Skip the browser when you can: watch the network calls once, then call the API directly (guide).
7. A short-lived, high-frequency routine, for example checking a run every 5 minutes, must carry a deadline in its prompt and delete itself when it passes (guide).
8. Do not ping other bots back and forth. Report once, then stop. Bot-to-bot conversation can use more of a usage limit than the routines themselves.
9. The usage limit is shared by all bots. Check current usage before any bulk change.
10. Never change another bot's routines or memory yourself. Message the owning bot once, after the usage limit has reset.

Not tested here: the numbers in the guides, and how each rule changes real usage. Treat the list as a checklist, not as measured savings.
