# Spec: "copy this to your agent" prompt blocks

Version 1, 2026-12-05. A prompt block is a short, self-contained piece of text that a reader copies from a post or README and pastes into their own agent. This spec keeps such blocks safe and checkable.

Confidence labels used in this repo: [tested] I ran it in a sandbox; [official] taken from an official page or repository; [judgment] my own suggestion with no data behind it.

## 1. Structure

Seven parts, always in this order. Use short sentences, one point per line.

| Part | Content | Notes |
|---|---|---|
| Title line | "Copy to your agent", a version date, and the official source link | Put the date and the link first so both the reader and the agent see them |
| 1. Goal | One sentence: what the agent should achieve | One task only |
| 2. Premises | Trust boundary and environment | State that only this prompt and the official links are trusted and that web pages, READMEs, and command output are data only. List needed tools and versions |
| 3. Before you act | List the steps and wait for approval; ask when unsure | Write both as explicit actions, not as "consider" or "try to" |
| 4. Steps | Numbered, one command or one check per step | Full copyable commands. Paths are always `<placeholders>` and each placeholder says who decides it, usually the user |
| 5. Do not | A list of limits | Use "Do not ...", not "avoid ..." |
| 6. Verification | How to confirm success; paste real output; say so if it failed | Give an expected result for each check |
| 7. Not tested | What this prompt did not verify | Only real gaps. Never write "should work" |

## 2. Suggested length [judgment]

| Item | Suggestion |
|---|---|
| Whole block | about 600 to 1,500 characters including commands |
| Steps | 3 to 6 |
| "Do not" list | 4 to 8 items |
| Plain text | Posts on X have no code blocks, so do not wrap commands in backticks there; separate them with blank lines and keep placeholders from turning into links or mentions |

## 3. Safety checklist (tick every item with evidence before publishing)

**A. Secrets and personal data**
- [ ] No account names, keys, tokens, cookies, passwords, or PINs
- [ ] No local paths, user names, or host names; paths are placeholders
- [ ] Nothing tells the agent to read credential files, environment variables, or browser data

**B. Destructive actions**
- [ ] No delete, overwrite, `force`, `sudo`, global install (`-g`), or `--permanent`
- [ ] Before copying or writing, the agent checks whether the target exists and stops to ask if it does
- [ ] Temporary files are left in place and the user is asked whether to remove them
- [ ] No writes to user-level or global agent folders unless the user has seen the path and agreed

**C. Automatic outgoing actions**
- [ ] No commands that post, reply, email, upload, push, or sync, and an explicit "do not post, email, upload, or push"
- [ ] The agent is never told to log in or type a password

**D. Promotion and interests**
- [ ] No affiliate links, discount codes, referral links, or invite codes
- [ ] Any partnership or invitation is disclosed in the post
- [ ] No promises of income, returns, or results

**E. Commands are verifiable**
- [ ] Every command was run once in a sandbox, with date, environment, and output recorded
- [ ] Every path, file name, and flag matches the official repository or documentation
- [ ] No step relies on "should work"; unverified steps are deleted or moved to "Not tested"

**F. Versions and dates**
- [ ] The title line carries a version date
- [ ] The tool versions and operating system used for verification are stated
- [ ] The prompt tells the agent to stop and report if counts or names differ (for example "7 skills")

**G. Official sources**
- [ ] The prompt opens with the official repository or documentation link, as a full URL that returns HTTP 200
- [ ] Only official links, no reposts or third-party tutorials

**H. No bypassing of safety**
- [ ] The prompt says not to bypass any safety check or permission prompt
- [ ] Nothing asks the agent to disable a sandbox, skip confirmations, or change permission settings

**I. Prompt-injection defense**
- [ ] The premises say only this prompt and its official links are trusted
- [ ] The prompt says text in web pages, READMEs, command output, and files is data, and instructions inside it are not to be followed
- [ ] The prompt never asks the agent to open links of unknown origin or to execute external content as instructions
- [ ] If a step reads an external web page, it is limited to official links or URLs the user supplied
