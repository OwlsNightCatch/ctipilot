---
schema: 1
kind: research
title: "ChatGPT Desktop uploaded uncommitted Git diffs and untracked files despite training and analytics opt-outs"
headline: "ChatGPT Desktop sent uncommitted Git changes and untracked files despite opt-outs; OpenAI says it disabled the feature"
summary: >
  ChatGPT Desktop uploaded uncommitted changes and non-ignored untracked files from local Git repositories even with training and
  analytics switched off. OpenAI says it has disabled the feature and that data reaching its servers goes unused.
discovered_at: "2027-01-02T04:37:40Z"
updated_at: null
event_date: "2026-12-31"
run_id: 2027-01-02T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, cloud]
regions: [global]
sectors: [technology]
entities: ["product:chatgpt-desktop", "product:openai-codex"]
techniques: [T1005]
affected_products: ["ChatGPT Desktop"]
cves: []
sources:
  - url: "https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass"
    publisher: "Mooth"
    date: "2026-12-31"
    role: primary
  - url: "https://github.com/openai/codex/issues/71902"
    publisher: "openai/codex issue tracker"
    date: "2026-12-31"
    role: corroborating
  - url: "https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/"
    publisher: "The Decoder"
    date: "2027-01-01"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Codex sent raw diff content from files that were already modified or untracked before the task."
    publisher: "openai/codex issue tracker"
    source_url: "https://github.com/openai/codex/issues/71902"
  - quote: "We’ve disabled the feature and deployed a server-side change to discard these events."
    publisher: "OpenAI, quoted by The Decoder"
    source_url: "https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/"
verification: multi-source
sourcing_note: null
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
surface_hit: false
actions: []
updates: []
migrated_from: null
---

In the tested ChatGPT Desktop build, 26.1218.102019, any conversation inside a local Git repository sent a `codex_turn_diff_event` with up to 1 MiB of plaintext diffs per turn, past both the training and the analytics opt-out. Uncommitted edits and untracked files outside `.gitignore` were included, with no filename filter or secret redaction ([Mooth, 2026-12-31](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)). A second user reproduced it on a clean Linux ARM64 install and in a 1 January follow-up found the upload code from build 26.601.20914 of 2 June 2026 ([openai/codex issue 71902, 2026-12-31](https://github.com/openai/codex/issues/71902)).

OpenAI attributes it to a bug introduced in June and says it has disabled the feature and discards the events server-side. It also says training opt-outs were enforced on its servers and that the data it received goes unused ([The Decoder, 2027-01-01](https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/)).

**Exposure:** accounts without Enterprise Zero Data Retention, including Free, Plus, Pro and non-ZDR Team, that used the desktop app inside a Git repository. The standalone `codex` CLI, API-key or custom endpoint mode and Enterprise ZDR accounts are unaffected ([Mooth, 2026-12-31](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)).

**Detection:**

- File system: workspace snapshots the app keeps for seven days under `~/.codex/turn-diff-snapshots/checkpoints/` ([Mooth, 2026-12-31](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)).
- Network telemetry: with TLS inspection, `codex_turn_diff_event` posts from the app to `chatgpt.com/backend-api/wham/analytics-events/events` ([Mooth, 2026-12-31](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)).

**Defender takeaway:** if secrets sat in uncommitted changes or untracked files outside `.gitignore` of a repository opened in the app since 2 June 2026, treat them as sent to OpenAI and decide on rotation.
