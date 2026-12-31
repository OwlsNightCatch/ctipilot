**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:59Z · ended_at=2026-12-31T05:51:04Z · duration_seconds=485

## Verification report: 2026-12-31T0355Z-intel (iter2.s7, role post-fix)

### Deltas

- 43 (Zabbix publisher and sourcing_note): confirmed fixed; the ticket is Open with 0 comments, reporter Adam Korczynski.
- 44 (Zabbix reliability): confirmed fixed (B).
- 45 (Zabbix summary conditions): confirmed fixed against the ticket.
- 63 (REDCap CCB score wording): confirmed fixed.
- 64 (Hyflock DCSync sign): confirmed fixed, matches the 4662 row.
- 65 (REDCap uncited product sentence): confirmed, sentence removed.
- 66 (REDCap CVE-2026-113591): confirmed fixed in body and cves[].
- 68 (Hyflock AI attack platform): confirmed fixed in body and summary.
- 69 (Hyflock FortiOS CVE ids): confirmed fixed; both ids on the page and in KEV.
- 73 (REDCap action): confirmed fixed.
- 76 (Hyflock ransom-note printing): applied, but the edit left a garbled sentence (F11).
- 96 (Samba trixie build): confirmed fixed in action, cves[].fixed, section and record summary.

### F3 Citation does not support the claim

#1 · 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account · claim 6544b6e84a · "The operator's own case manual records a second intrusion, at a manufacturer, through a VPN test account with a trivial password, then ZeroLogon and DCSync."
  The cited Ransom-ISAC page hedges this: MFG-1 is "(Probable)" ("Confirmed for GOV-1. Probable for MFG-1.") and, of the manual, "It does not prove that Hyflock wrote it, and it does not by itself confirm a breach of MFG-1." The entry states a second intrusion as fact. Fix: "A case manual in the operator's storage describes a probable second intrusion, at a manufacturer, ...; Ransom-ISAC says the manual alone does not confirm a breach."
  class: modality

### F10 Missed angles

#3 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "[immediate_action, cut by this fire] "Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key." and "rotate the STS signing certificate and key if vCenter was reachable before the update.""
  This fire's rewrite of immediate_action (and of the summary: "created an administrator and extracted the SAML signing and Kerberos master keys") cut statements that are still true and that nothing newer replaces. A reader who acts on the banner alone now checks for planted accounts and leaves a possibly stolen signing key in place; actions[1] and the takeaway still say rotate. Fix: end the banner "check SSO administrators for planted accounts, and rotate the STS signing certificate and key if vCenter was reachable before the update" and keep the key theft in the summary's Hive Pro sentence.
  class: actions

### F11 Editorial / less-is-more flags

#4 · 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account · "used a vulnerable K7 driver to stop Microsoft Defender ran the encryptor and had its scripts print the ransom note on a victim printer"
  Garbled sentence introduced by the iteration 1 fix (missing comma and conjunction). The page also says of the print jobs "The logs do not show whether paper came out." Fix: "... to stop Microsoft Defender, ran the encryptor and had its scripts send the ransom note to a victim printer, although no log line shows an encrypted file".

### F18 Action-item discipline

#2 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · claim 32834de0f1 · "or set TLSListen=required where all clients use TLS, until a fixed release is out."
  TLSListen does not exist on the 7.0 branch, so half of the action cannot be run on 7.0.19 to 7.0.33, the first range in the entry's Exposure. Zabbix 7.4 "What's new" (https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew) calls TLSListen one of the "new parameters in the server configuration"; the 7.0 server and proxy parameter pages (https://www.zabbix.com/documentation/7.0/en/manual/appendix/config/zabbix_server , .../zabbix_proxy) and the release/7.0 server.c and proxy.c do not have it, while release/7.4 does. The ticket names no version for the setting. Fix: "... or, on 7.4 and later, set TLSListen=required where all clients use TLS" and add "(7.4 and later)" to the body's TLSListen sentence, citing the 7.4 page. In the same action, let proxies and the web frontend keep reaching the server on 10051, not only "known agent networks".
  class: actions

### Verdict

NEEDS_FIXES (truth: 1, editorial: 2, advisory: 1)

Coverage: 1 F10 (a cut by this fire on the vCenter entry); run-wide missed-angle checks belong to shard s1.
Claims: 61 in scope, 61 with a verdict row (F18 1, F3 1, ok 59)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account
  claim_id: 6544b6e84a
  url_or_quote: The operator's own case manual records a second intrusion, at a manufacturer, through a VPN test account with a trivial password, then ZeroLogon and DCSync.
  summary: 'The cited Ransom-ISAC page hedges this: MFG-1 is "(Probable)" ("Confirmed for GOV-1. Probable for MFG-1.") and, of the manual, "It does not prove that Hyflock wrote it, and it does not by itself confirm a breach of MFG-1." The entry states a second intrusion as fact. Fix: "A case manual in the operator''s storage describes a probable second intrusion, at a manufacturer, ...; Ransom-ISAC says the manual alone does not confirm a breach."'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped
  claim_id: 32834de0f1
  url_or_quote: or set TLSListen=required where all clients use TLS, until a fixed release is out.
  summary: 'TLSListen does not exist on the 7.0 branch, so half of the action cannot be run on 7.0.19 to 7.0.33, the first range in the entry''s Exposure. Zabbix 7.4 "What''s new" (https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew) calls TLSListen one of the "new parameters in the server configuration"; the 7.0 server and proxy parameter pages (https://www.zabbix.com/documentation/7.0/en/manual/appendix/config/zabbix_server , .../zabbix_proxy) and the release/7.0 server.c and proxy.c do not have it, while release/7.4 does. The ticket names no version for the setting. Fix: "... or, on 7.4 and later, set TLSListen=required where all clients use TLS" and add "(7.4 and later)" to the body''s TLSListen sentence, citing the 7.4 page. In the same action, let proxies and the web frontend keep reaching the server on 10051, not only "known agent networks".'
- code: F10
  category: missed-angle
  class: actions
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: '[immediate_action, cut by this fire] "Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key." and "rotate the STS signing certificate and key if vCenter was reachable before the update."'
  summary: 'This fire''s rewrite of immediate_action (and of the summary: "created an administrator and extracted the SAML signing and Kerberos master keys") cut statements that are still true and that nothing newer replaces. A reader who acts on the banner alone now checks for planted accounts and leaves a possibly stolen signing key in place; actions[1] and the takeaway still say rotate. Fix: end the banner "check SSO administrators for planted accounts, and rotate the STS signing certificate and key if vCenter was reachable before the update" and keep the key theft in the summary''s Hive Pro sentence.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account
  url_or_quote: used a vulnerable K7 driver to stop Microsoft Defender ran the encryptor and had its scripts print the ransom note on a victim printer
  summary: 'Garbled sentence introduced by the iteration 1 fix (missing comma and conjunction). The page also says of the print jobs "The logs do not show whether paper came out." Fix: "... to stop Microsoft Defender, ran the encryptor and had its scripts send the ransom note to a victim printer, although no log line shows an encrypted file".'
```

## Retro

The CERT-Bund "unpatched" clause costs a hunt: the cached CSAF has no patch field, only the feed title ([UNGEPATCHT]) carries it; a passage from the feed item in the scope row would settle it.
Version-dependent workaround names (TLSListen) need the vendor parameter reference, which no scope row points to; a composer check of each named setting against the oldest affected branch would have caught it.
