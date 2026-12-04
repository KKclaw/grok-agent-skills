---
name: watch-until-done
description: >-
  Use when another agent hands you an outside job to watch (an app task, a
  long build, a render) and asks to be told when it finishes: poll only while
  something is being watched, report each completion once, and pause the
  routine when nothing is left.
---
# Watch until done

Goal: a watcher that polls only while there is something to watch. It wakes on a new handoff, reports each finished job to whoever asked, and goes quiet when the list is empty.

## State
Keep one watch list file in your project, for example `<project>/watch/watchlist.md`. One line per job:

`id | requester | where to look (path or glob) | done condition | started at (with timezone) | status: watching / done / stuck`

The file is the only source of truth. Every run reads it first and writes it last.

## When a handoff arrives
1. Append the job to the watch list with status `watching`.
2. Make sure exactly one polling routine exists and is running. If it does not exist, create it with a short interval (for example every 5 minutes) whose prompt is "run the poll step of the watch-until-done skill on `<watch list path>`". If it exists but is paused, resume it. Never create a second one.
3. Tell the requester in one line that you are watching the job.

## Poll step
1. Read the watch list. If no line says `watching`, pause the routine and end silently.
2. For each `watching` job, check its done condition with a read-only command. Examples: an output file exists and is not empty, a log contains a final result line, a process has exited.
3. If a job is done, set it to `done` and message the requester once. Include the job id, the finish time with timezone, and the path to the full result.
4. If a job shows no progress for longer than its expected time (default 30 minutes), set it to `stuck` and tell the requester what you saw. Do not fix or resend it yourself.
5. Write the watch list back. If nothing is still `watching`, pause the routine.
6. If nothing changed, end silently with no message.

## Rules
- Read only. Never type into, click in, or send anything to the watched app, and never close or modify the user's files.
- Never spend money or install anything.
- If the watched machine is unreachable, retry on the next run. After 3 failures in a row, report it to the requester.
- Report times in the user's timezone with a zone label.

Not tested here: behavior on platforms other than the one this was written for, and how long a real job takes to be noticed.
