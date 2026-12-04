---
name: cheap-model-delegation
description: >-
  Use before doing a simple, well-specified, or token-heavy task yourself, such
  as reading many images, bulk file edits, boilerplate, test scaffolding,
  summarizing long logs, translation, or docs: hand it to a cheaper model or
  CLI agent with a written spec, then verify the result yourself.
---
# Cheap-model delegation

You set the rules and a cheaper model does the labor. This skill is tool-neutral: use any headless coding agent or model CLI that can read and write files in a working directory. Replace `<delegate-cli>` below with the command you actually have.

## When to delegate
Delegate when the task can be written down as a spec and needs no judgment while it runs:
- Reading or describing images, screenshots, plots, PDFs, or product pages.
- Boilerplate, refactors with a clear rule, adding tests, fixing lint, renaming across files.
- Summarizing long logs, CSVs, or docs; extracting tables or numbers.
- Translation, formatting, writing docs from a spec.
- Running a script with several parameter sets and collecting results.

Keep for yourself: architecture and design decisions, deciding what happens next, debugging that needs reasoning across the system, anything that touches credentials, purchases, or messages to people, and the final review.

## How to call it
```
<delegate-cli> --workdir <project-directory> "<task spec>"
```
Pass a long spec as a file or through standard input if your tool supports it. Keep a log of every prompt and output so you can audit it later. Long jobs can run in the background while you do other work.

## Writing the spec
1. The goal in one sentence.
2. The exact files or folders it may touch, and what it must not touch (for example: no `git push`, no network uploads, no deleting data).
3. The rules to follow: style, naming, units, output language.
4. An acceptance check it must run itself, for example a test command that must pass.
5. What to report back: a short summary, the changed files, numbers, or the path of a result file.

## After it finishes
- Read the summary, then verify: run the acceptance check yourself and skim the diff (`git diff --stat`, then the key hunks). Spot-check; do not re-read everything.
- If the result is wrong, send a corrected and more specific spec instead of fixing it all yourself.
- You are responsible for the quality of what you pass on.

Not tested here: any specific vendor CLI. The pattern is general; the command line is a placeholder.
