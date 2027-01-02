---
name: composition-lessons
description: Open before you compose or update an entry from recap posts, copied sentences, informal prose, domain names, status pages or a newer fact.
type: feedback
area: pipeline
---

# Composing entries

## Rules

- **Fetch the fuller original that a recap or talk-show style post links to, and cite that as primary, even when it is weeks older.** Why: the recap's paraphrase of a technical detail can differ from the original, and composing from it risks old news as new. On 2026-09-21 a recap said NetSupport persisted via "a Run key and a scheduled task". The linked original said it "registers its own COM object".
- **When you lift a sentence from an entry, lift its `sources[]` record with it.** Why: otherwise the clause lands on whatever citation was already there. A CVE was called exploited on the strength of Adobe's "not aware of any exploits" bulletin, with the real observer uncited.
- **Search the page for every control name and privilege level before you write the sentence.** Why: informal prose with adjacent controls, researchers and bugs comes out fluent, cited and backwards. 2026-08-08: "SIP does not block" where the post says the bug does not bypass SIP, and "read and write as root" for a download-only bug.
- **Judge every plainly written domain yourself.** Legitimate infrastructure that the malware calls (a public relay directory, an impersonated real service) may be named. Attacker-registered C2 and staging domains may not. Why: the gate flags hashes, routable IPv4 addresses and defanged strings (`[.]`, `(.)`, `[dot]`, `hxxp`), and a plain attacker domain passes it.
- **Carry a vendor's generation pattern for hunting, without example hostnames.** Why: a generation-pattern hunt rule is not an indicator list, and holding back detection depth as if it were an IOC is a defect. A signature that matches attacker domains stays out (`prompts/cti-run.md`, prime directive 3), so write the pattern as behaviour.
- **Count as a second source one that made its own determination**, for example a KEV listing over a vendor advisory, a CNA's own scoring, or a vendor patch announcement over a researcher advisory. Why: independence is first-hand observation, not count.
- **Look for a status page's per-incident permalink in its own HTML before you cite the landing page** (`status.connectwise.com/pages/incident/<id>/<id>`). Do not switch to an anchored URL on a page that answers 403 on every transport: it raises a `source-urls` warning.
- **When a later edit of this fire's record cites a newer fact, the record needs a stamp after that fact.** `tools/entry_record.py amend` keeps the record's `at` and has no option to set it.

## Recorded elsewhere

- [0001](../docs/adr/0001-no-iocs.md) and [0083](../docs/adr/0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md): no indicators, and where detection code may stand.
- [cti-run.md](../prompts/cti-run.md), Phase 4: the claim table, one source per clause, quotes, canonical phrasing.
