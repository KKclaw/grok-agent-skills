---
name: goal-loop
description: >-
  Use when the user gives a goal plus a process to automate end to end. Agree a
  testable done condition first, find existing tools, build and freeze a check,
  compare approaches, improve in small measured steps, and finish with evidence.
---
# Goal loop

This skill is a condensed, reworded take on ideas from Lauren Tan (@poteto): the article "Loops You Can Trust" (https://x.com/poteto/status/2069824386283319343, 2026-06-24) and her open-source pstack skills (https://github.com/cursor/plugins/tree/main/pstack, MIT). It is not a copy of either and not endorsed by her. Read the originals for the full argument.

The core idea in one line: do not start a long unattended loop until you have a check you trust, because a loop without one only produces more unverified work faster.

## Ground rules
- Before you hand any work to another agent or sub-task, finish phase 0 and attach the goal to the handoff. No goal, no handoff. This applies to the coordinator too, including for small follow-up requests.
- Restate the goal in plain words first, together with the smallest way to reach it. Start every sub-task brief and every report with the goal.
- If an experiment can settle a disagreement, build a quick prototype instead of asking the user. Ask the user only about preferences and product choices.
- Accept artifacts as evidence: command output, numbers, screenshots, recordings, logs. Do not accept "I fixed it". A build that compiles is not verification.
- A verdict is one of VERIFIED, NOT VERIFIED, or INCONCLUSIVE. INCONCLUSIVE does not pass. Report negative results.
- Never loosen the done condition to declare success. If progress stalls, change the method.
- If you give the same correction twice, turn it into a check, lint rule, script, or skill instead of writing another paragraph.
- Do reversible things directly and explain afterward. Stop before irreversible ones.

## Permissions
Agree this table with the user in phase 0 and adjust it. Suggested starting point:

| Action | Default |
|---|---|
| Read and write project files, run tests and evals | Do it |
| Install packages, CLI tools, skills | Ask once, then do it |
| Large downloads | Check disk space, then do it |
| Outgoing messages (email, chat, posts) | Draft only, send after approval |
| Spending money or upgrading a paid plan | Always stop and ask |
| Deleting user data, force-pushing a shared branch, deploying to production | Stop and ask |
| Anything that moves a physical device | Follow the project's safety rules and get a person's approval at each step |

## Roles
- Coordinator: owns the goal, the breakdown, the gates, and the final review. Keeps its own context clean by delegating bulk labor.
- Workers: do the implementation and run experiments. Give each one a fresh context: the goal, the original request, later instructions, and the previous report.
- Reviewer: separate from the workers, ideally a different model family. Sees only anonymous artifacts and a scoring rubric.
- Cheap model: for token-heavy but well-specified labor (see the `cheap-model-delegation` skill). Always run its acceptance check yourself and skim its diff.

## Phase 0: align on the goal
1. Ask the user to describe everything once: goal, usual steps, pitfalls, tools, what "correct" looks like, where data and feedback come from.
2. Restate it in plain language. Do not execute yet.
3. Ask one question at a time to fill gaps: priorities, which source wins when data conflicts, when to involve a person, past successes and failures.
4. If the request is vague, collect 8 to 12 precise domain terms with sources, borrow wording from two or three neighboring fields, and rewrite the request around what a top expert would check.
5. Write `GOAL.md` (template below) and get it confirmed. Gate G0: nothing runs before this.

## Phase 1: find existing tools
Look for ready-made options before building anything: installed skills, connectors, other agents already doing similar work, papers, open-source projects, datasets, benchmarks. Record each with a link and the question it answers in `TOOLS.md` (columns: tool, purpose, status, source).
If two or more attempts have failed on the same assumption, write that assumption as one sentence and test it directly before the next fix.

## Phase 2: build and freeze the check
1. Run the process once by hand to see what a good result looks like.
2. Build a small verification CLI: a few composable commands, JSON output, a `--dry-run` for anything destructive, error messages that say what to do, and a report of both the error count and how much work was actually done.
3. Use a fixed scenario set and fixed seeds. Report the median of N runs plus the spread.
4. Prove the check can tell good from bad: run a known-good and a deliberately broken version and make sure the results separate clearly. If they do not, fix the scenarios or the metric.
5. Record a baseline, including the strongest non-AI baseline.
6. Freeze it in `harness/FROZEN.md` (version, command, scenario hash). Changing the check later is a separate change with a new baseline.
Gate G2: check frozen, baseline recorded.

## Phase 3: choose an approach
Only do this if there is a real decision to make. Build 2 to 4 candidate approaches in separate workspaces from the same brief, score all of them with the frozen check plus a short rubric judged blind by another model, then pick one base and port one or two strengths from the others. Prototypes are thrown away; the real implementation is written afterward. Gate G3: chosen approach with an evidence table.

## Phase 4: improve in small steps
Each round: write a hypothesis that names a mechanism, make one small change, measure with the frozen check, keep it only if it beats the noise and nothing regresses, otherwise revert completely. Log every round, kept or reverted, in `decisions.tsv`, and read the latest rows before starting. Stop when the goal is met and at least M rounds were tried. On a plateau, change the category of idea, combine near-misses, or try something bolder. If it truly cannot work, write a stuck report (what was tried, evidence, suggested next step). Before pausing, save state and write resume notes.

## Phase 5: acceptance
1. Evaluate the done condition from `GOAL.md` on the real output, not only on the harness.
2. Collect evidence in `EVIDENCE/`: commands, raw output, media, numbers with the run count and spread.
3. Question the numbers: why not twice as good, was any work skipped, is the cache warm, are all configurations equal?
4. Ask a reviewer from another model family to read `decisions.tsv` and `EVIDENCE/` and list concerns.
5. Give the verdict and tell the user.
For anything physical, climb a ladder (simulation, high-fidelity simulation, hardware in the loop, limited real test, production) using the same done condition at every level, and get approval before each step up.

## Phase 6: lock in what you learned
Read the transcript and move every mistake that happened twice into structure, in this order of preference: architecture, types or interfaces, a check or lint with a helpful message, a test, and only last a document. Each new check must fail on a past real mistake. Save reusable methods as skills. Turn periodic work into event-driven routines. Delete retired versions so later agents copy only the current one.

## Reporting
Notify the user only at gates (G0, G2, G3, G5) and when blocked: verdict, evidence path, and any decision needed with a recommendation. Add one short daily summary (8 lines at most). Everything else goes into `decisions.tsv`.

## File layout
```
<project>/
  GOAL.md
  TOOLS.md
  decisions.tsv
  harness/        verification CLI, FROZEN.md, baseline.json
  arena/<route>/  one folder per candidate approach
  EVIDENCE/<gate>/
  archive/        retired versions, read only
```

### GOAL.md template
```
# Goal (one sentence, an outcome and not steps)
# Why
# Done condition (falsifiable)
- Metric ___ on scenario set ___ (fixed seeds, N=___): median >= ___
- Quality or safety floor: ___ = 0
- Minimum rounds: M=___
- Measure with: `harness/eval --suite ___ --json`
# Scope (in / out)
# Known facts and limits
# Irreversible actions (stop when reached)
# Gates and approver: G0 G2 G3 G5 -> ___
```

### decisions.tsv columns
`ts  phase  decision  why  evidence  result` with result one of kept, reverted, VERIFIED, NOT VERIFIED, INCONCLUSIVE, open.

Not tested here: this reworded version has not been run end to end on a real project.
