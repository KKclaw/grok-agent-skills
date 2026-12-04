# grok-agent-skills

English first, 繁體中文在後 (Traditional Chinese follows below).

## English

Six Agent Skills for people who run Grok Bot and similar agents, plus a small spec for "copy this to your agent" prompt blocks and a format checker for `SKILL.md` files.

Each skill is a folder with a `SKILL.md` file (name and description in the frontmatter, instructions in the body). Any agent that can load skills in this format can use them.

### Status: read this first

- The skills are written from the author's own working notes and rewritten to be tool-neutral. They have **not been tested** on other people's setups, and no usage or cost savings are claimed.
- The only thing checked automatically is the format: `python3 scripts/check_skills.py skills` verifies that every skill has a `name` that matches its folder and a `description`.
- Every skill ends with a "Not tested here" line that says what is unverified.
- This is not an official xAI project.

### Skills

| Skill | What it does | Tested? |
|---|---|---|
| `bot-routine-defaults` | Ten default rules for saving usage when you create bots and routines (events over polling, draft before sending, no bot-to-bot ping-pong) | No |
| `goal-loop` | A process for automating a goal end to end: agree a testable done condition, freeze a check, improve in small measured steps, finish with evidence. A reworded take on ideas from @poteto | No |
| `watch-until-done` | A watcher routine that polls only while a job is being watched and goes quiet when the list is empty | No |
| `x-bookmarks-digest` | Read-only digest of X bookmarks grouped by topic with fresh related posts | No |
| `off-box-backup` | Back up work from a hosted agent computer to a machine you control | No |
| `cheap-model-delegation` | Hand well-specified labor to a cheaper model with a written spec, then verify it yourself | No |

### Install

Copy the folders you want from `skills/` into the skills folder your agent reads. Where that folder is depends on the agent; follow its documentation. If a folder with the same name already exists, compare before you overwrite.

### Copy-to-your-agent prompts

`prompts/copy-paste-prompt-spec.md` describes a structure and a safety checklist for prompt blocks that readers paste into their own agent. `prompts/examples/obsidian-skills-install.md` is a worked example.

### Other people's work

`awesome.md` links to projects by other people, such as the official Obsidian skills. They are linked, not copied. `goal-loop` is a reworded summary inspired by Lauren Tan's article "Loops You Can Trust" (https://x.com/poteto/status/2069824386283319343) and her pstack skills (https://github.com/cursor/plugins/tree/main/pstack, MIT); it is not endorsed by her.

### Safety

No keys, tokens, or personal data are in this repository, and none of the skills needs one. If you adapt a skill, keep secrets out of it and keep outgoing actions (send, post, pay, publish) behind your approval.

### License

| Files | License |
|---|---|
| Code: `scripts/` | MIT, see `LICENSE` |
| Documents: `README.md`, `awesome.md`, everything in `skills/` and `prompts/` | CC BY 4.0, see `LICENSE-docs` |

Copyright 2026 KKclaw.

## 繁體中文

六個給 Grok Bot 與類似 agent 使用者的 Agent Skills，另附「複製給你的 agent」提示詞的規格，以及檢查 `SKILL.md` 格式的小工具。

每個 skill 是一個資料夾，裡面有一份 `SKILL.md`（開頭是 name 與 description，後面是指示）。能載入這種格式的 agent 都可以用。

### 狀態：請先讀這段

- 這些 skill 由作者自己的工作筆記改寫成不綁特定工具的版本，**還沒有在別人的環境測過**，也不宣稱能省多少用量或費用。
- 目前只有格式有自動檢查：`python3 scripts/check_skills.py skills` 會確認每個 skill 都有與資料夾同名的 `name` 和 `description`。
- 每個 skill 最後都有一行「Not tested here」，寫明哪些沒驗證。
- 這不是 xAI 官方專案。

### Skills

| Skill | 用途 | 已測試？ |
|---|---|---|
| `bot-routine-defaults` | 建立 bot 與 routine 時省用量的十條預設規則（事件優先於輪詢、對外動作先給草稿、bot 之間不要來回傳話） | 否 |
| `goal-loop` | 把目標自動化到底的流程：先定可驗證的完成條件、凍結檢查工具、小步量測改進、用證據收尾。這是改寫自 @poteto 想法的版本 | 否 |
| `watch-until-done` | 只在有工作要盯時才輪詢、清單清空就安靜的監看 routine | 否 |
| `x-bookmarks-digest` | 唯讀整理 X 書籤，依主題分組並附上相關新貼文 | 否 |
| `off-box-backup` | 把託管 agent 電腦上的成果備份到自己控制的機器 | 否 |
| `cheap-model-delegation` | 把規格明確的勞力工作用書面 spec 交給較便宜的模型，再自己驗收 | 否 |

### 安裝

把 `skills/` 裡想要的資料夾複製到你的 agent 讀取 skill 的資料夾。資料夾位置依 agent 而定，請看該 agent 的文件。已有同名資料夾時，先比對再決定要不要覆蓋。

### 複製給你的 agent 的提示詞

`prompts/copy-paste-prompt-spec.md` 說明讀者貼給自己 agent 的提示詞應有的結構和安全檢查表。`prompts/examples/obsidian-skills-install.md` 是一個實例。

### 他人的作品

`awesome.md` 列出別人的專案（例如 Obsidian 官方 skills），只放連結，不複製內容。`goal-loop` 是用自己的話改寫、靈感來自 Lauren Tan 的文章〈Loops You Can Trust〉（https://x.com/poteto/status/2069824386283319343）與她的 pstack skills（https://github.com/cursor/plugins/tree/main/pstack，MIT），並未獲她背書。她另一篇 Grok Bot 自動化指南只標題提及，因為我沒有查證過連結。

### 安全

這個 repo 裡沒有金鑰、token 或個人資料，所有 skill 也都不需要。改寫 skill 時請不要放進祕密，並讓對外動作（寄送、發文、付款、發布）都要經過你的同意。

### 授權

| 檔案 | 授權 |
|---|---|
| 程式：`scripts/` | MIT，見 `LICENSE` |
| 文件：`README.md`、`awesome.md`、`skills/` 與 `prompts/` 內所有檔案 | CC BY 4.0，見 `LICENSE-docs` |

Copyright 2026 KKclaw。
