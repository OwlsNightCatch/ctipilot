# Spawn brief: truth-TA (retrospective truth pass), quality audit 2026-12-20T1406Z-audit

Read `work/2026-12-20T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TA`: stamp `work/2026-12-20T1406Z-audit/truth-TA.started_at` first, append a line per entry to `truth-TA.progress`, write `truth-TA.claims.yaml` and `truth-TA.yaml`, stamp `truth-TA.ended_at` last.

- **Run id:** `2026-12-20T1406Z-audit`. **Today:** 2026-12-20 (UTC). **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-TA.ledger.yaml` (15 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md`
  - `entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md`
  - `entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md`
  - `entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md`
  - `entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md`
  - `entries/2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long.md`
  - `entries/2026-12-16/bacs-week-50-two-ceo-fraud-attempts-through-microsoft-teams.md`
  - `entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md`
  - `entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md`
  - `entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md`
  - `entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md`
  - `entries/2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based.md`
  - `entries/2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal.md`
  - `entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md`
  - `entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md`

## Pre-pass leads (`page-checks.txt`)

- Publica: `quote-literal` on the BPK evidence quote 'Zum jetzigen Zeitpunkt gibt es keine Hinweise, dass Daten der BPK gestohlen wurden.' against https://bpk.ch/hauptnavigation/cybervorfall
- Publica: `quote-literal` on the Publica newsletter quote 'Wir gehen davon aus, dass Personendaten abgeflossen sind.' against https://www.publica.ch/de/dokumente/cybervorfall-erkenntnisse-zum-datenabfluss

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

none for this batch

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line `note:`)

- Swiss wastewater plant (2026-12-16): the entry keeps the `public-sector` sector tag while its sourcing note says the operator type is not stated. Is the tag supported by a cited source?
- Ti&m and SIG (2026-12-18) filed as `routine` constituency incidents: Ti&m rests on one outlet's report of the company's statement, SIG on the utility's own undated notice plus two relays; neither has a vector or actor. Is each in the constituency (public sector or its suppliers) per its sources, and is the rating honest? SIG's length for a routine incident (cap: 120 words of prose before the labelled lines when techniques[] is empty): over?
- Lausanne tl (2026-12-17): keeps the `ot-ics` tag as its only theme; the headline was cut after the 12-19 fire's last verifier pass (an undated 'service runs' clause removed): read the current headline against its sources.
- Czech Interior Ministry: T1190 rests on a single unconfirmed flaw claim. Supported, or an access vector no source states?
- Publica / PK Softech: a Migros-Pensionskasse sentence is in a section but not in that record's summary (advisory).
- BTEE SA (2026-12-16): the 12-16 fire's iteration-5 registry edits (BTEE relation note) sat outside every verifier ledger: check the entry's `entities` keys and that `python3 tools/coverage_lookup.py entity "BTEE"` shows a relation whose note a cited source supports.
