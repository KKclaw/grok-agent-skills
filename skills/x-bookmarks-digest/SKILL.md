---
name: x-bookmarks-digest
description: >-
  Use when asked to organize someone's X (Twitter) bookmarks by topic and
  gather fresh related posts or news for each topic. Read-only.
---
# X bookmarks digest

Needs an X connection that can read the account's bookmarks. This skill only reads.

1. Identify the connected account, then fetch all of its bookmarks and page until the end. Also check bookmark folders.
2. For each bookmark keep the text, the author, the date, and the post URL in the form `https://x.com/<user>/status/<id>`. List link-only posts separately.
3. Group the bookmarks into 5 to 10 topics, with a rough count and a one-line summary for each.
4. For each main topic, search recent X posts and news for 3 to 5 good new items and keep the links. If the API answers HTTP 429, wait a minute and retry.
5. Flag risky items (spyware, uncensored or adult content) as unsuitable for public content.
6. Write a markdown report in the user's language and suggest one content angle based on the strongest topics.
7. Never post, like, bookmark, or send anything.

Not tested here: accounts with very large bookmark lists, and how complete the news search is for niche topics.
