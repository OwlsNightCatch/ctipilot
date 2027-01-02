**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T06:01:58Z · ended_at=2027-01-02T06:06:24Z · duration_seconds=266

## Verification report: 2027-01-02T0355Z-intel (iter5.s2, role confirmation)

### F3 Citation does not support the claim

#1 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · claim 059d517bf2 · "The crew then forced off virtual machines, deleted backup sets and launched the Rhysida encryptor as services on hypervisors [...] (summary: "launched Rhysida through services and Group Policy")"
  (low confidence) The page's closing verdict on the launch is hedged: 'Our assessment is that the crew launched the encryption and was checking on it', and 'None of the destructive scripts carries a timestamp'. Its At a glance list states 'It launched the encryptor four ways' flatly, and the entry follows that in body and summary. To narrow: 'Lupovis assesses that the crew launched ...'.
  class: modality

### F4 Unsupported / hallucinated facts

#2 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · claim 603cf0d484 · "event_date: "2027-01-01""
  (low confidence) 2027-01-01 is the Lupovis post's publication date. The post dates the intrusion: antivirus reports 'stamped 17:24 to 17:31 on 20 December', and the upload log 'shows a 674 MB database going out on 20 December'. If the intrusion and not the report is the underlying event, set event_date 2026-12-20.
  class: date

### F8 Needs more research

#3 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "**Detection:** (five items, none for the encryptor itself)"
  (low confidence) The page gives a name-independent process-command-line sign for the encryption stage that the Detection list omits: 'All of them run the same binary, w.exe (copied under many names), with the same three options: -d <path> for the target, -sr and -nobg', which it says match the publicly reported options of Rhysida's Windows encryptor. It would also catch the remote SMB encryption run from the staging server. It fits in the Process creation item.

### Verdict

CLEAN

Coverage: not run by this shard (checks 19 and 20 belong to s1); no second account of the Lupovis intrusion and no second exploitation report for CVE-2026-159748 found by search
Claims: 35 in scope, 35 with a verdict row (F3 1, F4 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  claim_id: "059d517bf2"
  url_or_quote: "The crew then forced off virtual machines, deleted backup sets and launched the Rhysida encryptor as services on hypervisors [...] (summary: \"launched Rhysida through services and Group Policy\")"
  summary: "(low confidence) The page's closing verdict on the launch is hedged: 'Our assessment is that the crew launched the encryption and was checking on it', and 'None of the destructive scripts carries a timestamp'. Its At a glance list states 'It launched the encryptor four ways' flatly, and the entry follows that in body and summary. To narrow: 'Lupovis assesses that the crew launched ...'."
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  claim_id: "603cf0d484"
  url_or_quote: "event_date: \"2027-01-01\""
  summary: "(low confidence) 2027-01-01 is the Lupovis post's publication date. The post dates the intrusion: antivirus reports 'stamped 17:24 to 17:31 on 20 December', and the upload log 'shows a 674 MB database going out on 20 December'. If the intrusion and not the report is the underlying event, set event_date 2026-12-20."
- code: F8
  category: needs-more-research
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: "**Detection:** (five items, none for the encryptor itself)"
  summary: "(low confidence) The page gives a name-independent process-command-line sign for the encryption stage that the Detection list omits: 'All of them run the same binary, w.exe (copied under many names), with the same three options: -d <path> for the target, -sr and -nobg', which it says match the publicly reported options of Rhysida's Windows encryptor. It would also catch the remote SMB encryption run from the staging server. It fits in the Process creation item."
```

## Retro

The Patchstack extract drops the 'Known to be exploited! (KEV)' badge, which is the entry's evidence quote and the base of its exploited status, so it had to be dug out of the raw HTML.
Keeping that badge (and the CVE/version details table) in the extract would make the next pass cheaper at equal rigour.
