**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-03T04:24:57Z · ended_at=2026-12-03T04:29:11Z · duration_seconds=254

## Verification report: 2026-12-03T0356Z-intel (iter2, role fix-check)

### Deltas

- 1 (7zr.exe 'console'): confirmed fixed. The body now reads 'downloads the legitimate 7-Zip extractor'; ASEC's page reads 'the downloaded 7zr.exe is a legitimate 7-Zip tool to decompress files' and has no console wording.
- 2 (Defender takeaway scope): confirmed fixed. The blanket stance is tied to ASEC's own hedge ('may not remove') and Microsoft's statements (reinstalling removes neither component; withdraw packages from deployment shares, package-manager caches, synchronized folders) sit in a separate Microsoft-cited sentence the page carries.
- 3 ('independently'): confirmed fixed. The word is gone from the body and the sourcing_note says each source reports from its own analysis; Microsoft's References list the ASEC post, consistent with that.
- 4 (credibility): entry now reads B/2, which fits the entry's own vendor contradiction. But the run record still says (B1), see finding 1 (F4), and the record's fields still name classification although the block equals the base, see finding 3 (F11).
- 5 (record summary): confirmed fixed. The summary now states the three execution paths, DeviceSync and the separate native backdoor, all in the section; nothing about survival after reinstall.
- 6 (NFS2ROOT sourcing_note): the composition-rationale clause is gone and 'sourcing_note' is in the record's fields. The note still runs four sentences (pre-existing, advisory, not re-raised).

### F3 Citation does not support the claim

#2 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · claim 1e256e90c6 · "(low confidence) a bundled interpreter started by the installer, a Run value or a task that launches discovery shells (Windows version, group membership, network configuration)"
  (low confidence) Microsoft says the Run value and the scheduled task relaunch the packaged interpreter at sign-in, and that 'the bundled DeviceSync Python runtime launch[ed] cmd.exe with commands including ver, whoami /groups, and ipconfig /all'. The Detection line reads as if the Run value or task itself launches the discovery shells, which skips the interpreter in between and would send a hunter to the wrong parent process. Suggested wording: a Run value or task that starts the bundled interpreter, which then launches discovery shells.
  class: attribution

### F4 Unsupported / hallucinated facts

#1 · runs/2026-12-03/2026-12-03T0356Z-intel · "update record moves the entry to multi-source (B1), adds execution paths, persistence and detection behaviour"
  The run record's note says the SoftwareOK update moves the entry to Admiralty B1, but the entry on disk now carries classification reliability B, credibility 2 (the iteration 1 fix set credibility 1 back to 2, so B2). The note is stale against the published entry. Fix: write (B2), or drop the code from the note.
  class: attribution

### F11 Editorial / less-is-more flags

#3 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · "fields: [actions, body, classification, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification]"
  The 2026-12-03T04:14:35Z record names classification as changed, but after the iteration 1 fix (credibility 1 back to 2) the classification block equals the run's base (reliability B, credibility 2) and the word diff shows no change to it. Drop classification from the record's fields.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 2)

Coverage: no missed angle found
Claims: 11 in scope, 11 with a verdict row (F3 1, ok 10)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: runs/2026-12-03/2026-12-03T0356Z-intel
  url_or_quote: "update record moves the entry to multi-source (B1), adds execution paths, persistence and detection behaviour"
  summary: "The run record's note says the SoftwareOK update moves the entry to Admiralty B1, but the entry on disk now carries classification reliability B, credibility 2 (the iteration 1 fix set credibility 1 back to 2, so B2). The note is stale against the published entry. Fix: write (B2), or drop the code from the note."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  claim_id: 1e256e90c6
  url_or_quote: "(low confidence) a bundled interpreter started by the installer, a Run value or a task that launches discovery shells (Windows version, group membership, network configuration)"
  summary: "(low confidence) Microsoft says the Run value and the scheduled task relaunch the packaged interpreter at sign-in, and that 'the bundled DeviceSync Python runtime launch[ed] cmd.exe with commands including ver, whoami /groups, and ipconfig /all'. The Detection line reads as if the Run value or task itself launches the discovery shells, which skips the interpreter in between and would send a hunter to the wrong parent process. Suggested wording: a Run value or task that starts the bundled interpreter, which then launches discovery shells."
- code: F11
  category: editorial-advisory
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  url_or_quote: "fields: [actions, body, classification, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification]"
  summary: "The 2026-12-03T04:14:35Z record names classification as changed, but after the iteration 1 fix (credibility 1 back to 2) the classification block equals the run's base (reliability B, credibility 2) and the word diff shows no change to it. Drop classification from the record's fields."
```

## Retro

The lore.kernel.org announcement is walled by an Anubis challenge on every rung and its cached extract is a 1,077-char stub, so the upstream fixed versions had to be confirmed from watchTowr's version table and the Debian tracker instead.
Probe.json's per-source shape (state / items) is not documented in the brief; counting the run record's probe tallies took two calls. A one-line summary count in the brief would save them.
