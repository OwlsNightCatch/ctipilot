**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T06:21:24Z · ended_at=2027-01-02T06:27:32Z · duration_seconds=368

## Verification report: 2027-01-02T0355Z-intel (iter6, role fix-check)

### Deltas

- 1 (France, Franceinfo identities): confirmed fixed; the page says 'Franceinfo a pu confirmer l'identité de plusieurs personnes'. The record summary does not carry it (F11).
- 2 (ILIAS, partial): run-record note checked and true; turingpoint says ILIAS 8 has no fix and the stored May entry names no version 8.
- 3 (Rhysida launch hedge, declined): decline holds; the page's overview says 'It launched the encryptor four ways', and the entry says completion is not in the files.
- 4 (event_date): confirmed; crew 2026-12-20 matches the page's AV report and upload dates, insurer 2026-12-02 matches the first index round, now named in the body.
- 5 (encryptor options): confirmed fixed; '-d <path>', '-sr', '-nobg' as on the page.
- 6 (Foxit action wording): confirmed fixed; the eSign API guidance with 'Contact Foxit before reconnecting affected integrations' is on the release's raw page (the cached extract drops it).
- 7 (Foxit record summary, declined): advisory only, not reopened.
- 8 (insurer network detection): confirmed fixed, no address values; the 8 December disclosure stays in sourcing_note and nothing else relied on the removed sentence.
- 9 (service-principal sign-ins): confirmed fixed.
- 10 (Dataverse application users): confirmed fixed.
- 11 (inert-theft clause): fact is right, but the new relative clause attaches the bugs to the Brotli flaw (F11).
- 12 (first server's entry flaw): confirmed fixed.
- 13 (summary, older-iOS routing): confirmed fixed.
- 14 (T1087.004): confirmed; the page maps it.
- 15 (Keycloak Siemens action): confirmed fixed against SSA-252411.
- 16 (ProjectDiscovery sourcing note): confirmed fixed.

### F11 Editorial / less-is-more flags

#1 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "a WebKit use-after-free chained with the Brotli flaw CVE-2026-111497, whose own bugs leave automated Keychain, photo and app-container theft inert."
  'whose' attaches to the Brotli flaw CVE-2026-111497, so the sentence reads as if that flaw's bugs disable the theft. Ohey puts the bugs in the second server's code ('implementation bugs inside its custom collection wrapper keep automated Keychain, photo and app-container theft inert'). Split the sentence: '... chained with the Brotli flaw CVE-2026-111497. Bugs in that server's own collection code leave its automated Keychain, photo and app-container theft inert.'

#2 · 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits · "updates[].summary: 'The Interior Ministry established on 31 December that data at France Titres had been compromised [...] and a hacker claims about 13.3 million Housing Ministry profiles.'"
  The section now also says Franceinfo confirmed several people's identities in the published ID sample, and the record summary does not. It is the one sign that the sample holds real identity documents. Add a short clause to the summary, or leave it.

#3 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "techniques: [T1552.001, T1078.004, T1550.001, T1069.003, T1087.004, T1213.002, T1530, T1119, T1560.001, T1048]"
  The page describes the tunnel that carried the sync and maps it to T1572: 'the agent opened an SSH connection with dynamic port forwarding, ssh -D, which gives a local SOCKS5 proxy on 127.0.0.1:11080, and ran rsync 3.5.0 through it'. Add T1572.

#4 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "techniques: [T1078.002, T1053.005, T1572, T1090.001, T1003.002, T1518.001, T1685, T1068, T1489, T1021.002, T1569.002, T1490, T1484.001, T1567.002, T1486]"
  The page's technique table has 'T1003.006 DCSync / T1003.003 NTDS | ad_hashes.txt, 14 hashes incl. krbtgt' and its overview says the server 'holds secretsdump output for 14 domain accounts, krbtgt among them'. Neither id is listed, although the takeaway asks to rotate krbtgt. Add T1003.006 (or T1003.003).

### Verdict

CLEAN

Coverage: no missed angle found (fix-check: whole-run checks not run)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: "a WebKit use-after-free chained with the Brotli flaw CVE-2026-111497, whose own bugs leave automated Keychain, photo and app-container theft inert."
  summary: >-
    'whose' attaches to the Brotli flaw CVE-2026-111497, so the sentence reads as if that flaw's bugs disable the theft. Ohey puts the bugs in
    the second server's code ('implementation bugs inside its custom collection wrapper keep automated Keychain, photo and app-container theft
    inert'). Split the sentence: '... chained with the Brotli flaw CVE-2026-111497. Bugs in that server's own collection code leave its automated
    Keychain, photo and app-container theft inert.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits
  url_or_quote: "updates[].summary: 'The Interior Ministry established on 31 December that data at France Titres had been compromised [...] and a hacker claims about 13.3 million Housing Ministry profiles.'"
  summary: >-
    The section now also says Franceinfo confirmed several people's identities in the published ID sample, and the record summary does not. It is
    the one sign that the sample holds real identity documents. Add a short clause to the summary, or leave it.
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: "techniques: [T1552.001, T1078.004, T1550.001, T1069.003, T1087.004, T1213.002, T1530, T1119, T1560.001, T1048]"
  summary: >-
    The page describes the tunnel that carried the sync and maps it to T1572: 'the agent opened an SSH connection with dynamic port forwarding,
    ssh -D, which gives a local SOCKS5 proxy on 127.0.0.1:11080, and ran rsync 3.5.0 through it'. Add T1572.
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: "techniques: [T1078.002, T1053.005, T1572, T1090.001, T1003.002, T1518.001, T1685, T1068, T1489, T1021.002, T1569.002, T1490, T1484.001, T1567.002, T1486]"
  summary: >-
    The page's technique table has 'T1003.006 DCSync / T1003.003 NTDS | ad_hashes.txt, 14 hashes incl. krbtgt' and its overview says the server
    'holds secretsdump output for 14 domain accounts, krbtgt among them'. Neither id is listed, although the takeaway asks to rotate krbtgt.
    Add T1003.006 (or T1003.003).
```

## Retro

The cached extract of the Foxit press release drops its 'Foxit Account and eSign' and 'What Is New' parts; the eSign API action is supported only by html.txt, so an extract-only reader would raise a false F4. Having extract keep the whole release body would fix it.
