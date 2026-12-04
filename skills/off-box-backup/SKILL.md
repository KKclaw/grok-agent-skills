---
name: off-box-backup
description: >-
  Use when backing up important work (code, skills, docs, training data) from a
  shared or cloud agent computer to a machine you control, or when reminding
  that the agent computer is not durable storage.
---
# Off-box backup

## Why
A hosted agent computer can be rebuilt from an older saved copy by an update, recover, or reset action. Chat history is stored separately and usually survives. Code, datasets, skills, and training output on the machine may not. Never treat it as the only copy.

## What to back up, in priority order
1. Project source and docs. Exclude virtual environments, caches, and clones you can regenerate.
2. Your own skills.
3. Irreplaceable data and exported models.
4. Training run folders, only if the user wants them (they are often large).

Skip big third-party downloads that are easy to fetch again, unless asked.

## How
1. List folder sizes first.
2. Build dated archives in a backup folder named with a timestamp, plus a `MANIFEST.txt` that lists what each archive contains.
3. If the transfer path is flaky, split archives into pieces of about 20 MiB (`split -b 20M`). Check the size limit of whatever file-copy tool you use.
4. Copy to a machine you control and verify the copy with a listing made on that machine.
5. For source code going forward, prefer a private git remote over archives. Archives are for bulk data and as a safety net.
6. Do not suggest a reset as a recovery step. Prefer an update only when diagnosing a stuck machine, and warn that installed packages may not survive it.

## After the backup
Tell the user the destination, what was included and skipped, and that they should avoid reset, recover, or update while a support restore is in progress.

Not tested here: restore from these archives on a fresh machine.
