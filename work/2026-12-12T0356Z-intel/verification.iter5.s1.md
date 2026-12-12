**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:36:35Z · ended_at=2026-12-12T05:45:37Z · duration_seconds=542

## Verification report: 2026-12-12T0356Z-intel (iter5.s1, role post-fix)

### Deltas

- 1 (Vite EUVD wording): confirmed fixed. The body now reads 'inject an import that adds an outside file to the server.fs module allow list', verbatim from the EUVD record; 'module graph' and 'outside the project' no longer appear in a clause cited to EUVD.
- 3 (run-record Vite note): confirmed fixed. The note says exploitation rests on CISA's KEV listing and ENISA's EUVD record and that the GitHub advisory owns the technical facts and states none; the GHSA page (published 2026-11-10, updated 2026-11-30) carries no exploitation statement.
- 4 (run-record Huntress note): confirmed fixed. Update #7 says 'impacted since the first exploitation we observed on December 8' and the Background says 'On December 9, Huntress observed exploitation of NemesIIS'; the note states both.
- 9 (Secret Blizzard Exposure/Detection/takeaway): entry is outside shard s1; sanity-read only. Google's 'Deployment via Malicious RDP Files' section and Microsoft's 'restrict outbound RDP connection attempts to external or public networks' line both exist on the cached pages.

### F11 Editorial / less-is-more flags

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "the duration was unclear and its release names no CVE ([Polizeiticker Schweiz, 2026-12-11](https://polizeiticker.ch/artikel/neuenburg-onlinedienste-wegen-sicherheitsluecken-abgeschaltet-297551))"
  Advisory, not blocking: the clause is true, but it describes the canton's own 2026-12-11 release and cites a police-news relay (Polizeiticker, 'Quelle der Nachricht: Kanton NE'). The canton's release is readable at https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives (fetched this iteration, 'Publié le 11 décembre 2026'; 'nouvelles vulnérabilités critiques', 'nouveau correctif urgent durant la nuit de jeudi à vendredi', 'Si pour certains sites, la connexion est rétablie', no CVE named). Citing it would carry the 'names no CVE' and 'duration unknown' facts at source. The run record's Coverage gaps line 'the ne.ch communique for the 2026-12-11 Neuchâtel shutdown was not reachable' no longer holds: the page was reachable by the slug of the title in the ne.ch listing.

### Verdict

CLEAN

Coverage: no missed angle found (Helsana phishing and Manor are private-sector with no constituency nexus; Mobiliar, Fenaco, Nestlé claimants are already logged as borderline drops)
Claims: 52 in scope, 52 with a verdict row (ok 52)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "the duration was unclear and its release names no CVE ([Polizeiticker Schweiz, 2026-12-11](https://polizeiticker.ch/artikel/neuenburg-onlinedienste-wegen-sicherheitsluecken-abgeschaltet-297551))"
  summary: "Advisory, not blocking: the clause is true, but it describes the canton's own 2026-12-11 release and cites a police-news relay (Polizeiticker, 'Quelle der Nachricht: Kanton NE'). The canton's release is readable at https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives (fetched this iteration, 'Publié le 11 décembre 2026'; 'nouvelles vulnérabilités critiques', 'nouveau correctif urgent durant la nuit de jeudi à vendredi', 'Si pour certains sites, la connexion est rétablie', no CVE named). Citing it would carry the 'names no CVE' and 'duration unknown' facts at source. The run record's Coverage gaps line 'the ne.ch communique for the 2026-12-11 Neuchâtel shutdown was not reachable' no longer holds: the page was reachable by the slug of the title in the ne.ch listing."
```

## Retro

The scope's per-claim passages plus one grep per cached page covered 52 claims quickly; the ledger had no passage for the ICTjournal and Inside IT absence/relay claims, so those needed a direct read.
A relay cited for a publisher's own release (Polizeiticker for ne.ch) is not flagged by the ledger; listing the publisher's own index when a source dates its notice from a relay would catch a readable primary earlier.
none otherwise
