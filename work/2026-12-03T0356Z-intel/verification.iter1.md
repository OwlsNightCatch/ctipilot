**Model:** You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5.
**Timestamps:** started_at=2026-12-03T04:17:14Z · ended_at=2026-12-03T04:23:28Z · duration_seconds=374

## Verification report: 2026-12-03T0356Z-intel (iter1, role first)

### F3 Citation does not support the claim

#1 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · claim 7be8d2c5a3 · "downloads the legitimate 7-Zip console extractor and a package holding a Python runtime and a remote-access tool ... ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/))"
  ASEC's Table 2 reads '7zr.exe | Legitimate 7-Zip tool to decompress files' and the text 'the downloaded 7zr.exe is a legitimate 7-Zip tool to decompress files'; the page has no 'console' or command-line wording (grep for console, command-line, command line returns nothing). The qualifier is Microsoft's ('7zr.exe, a legitimate reduced command-line extractor'), so it is cited to the wrong page. Fix: drop 'console' or say 'a legitimate 7-Zip extractor', or attribute the command-line wording to the Microsoft post.
  class: attribution

#2 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · claim 345af17a81 · "(low confidence) **Defender takeaway:** treat every host that ran an affected installer or updater as compromised: isolate it, remove the Python tool and its startup entry, check separately for the native backdoor and rotate its credentials from a clean system, because reinstalling the utility removes neither ... ([Microsoft, 2026-12-03])"
  (low confidence) The cited Microsoft post conditions both steps: 'Isolate devices with confirmed backdoor execution using Microsoft Defender for Endpoint' and 'Where exposure is established, revoke sessions and rotate affected credentials from a clean system'. The entry drops those conditions and widens to 'every host that ran an affected installer or updater' under the Microsoft citation (the actions[0] item correctly keys isolation to a Python interpreter, Run value or task). Fix: scope the sentence to hosts where the tampered installer or its payload executed, or present the blanket stance as the entry's own conservative advice, not Microsoft's.
  class: scope

#3 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · claim 3fe8f58d33 · "(low confidence) Microsoft Threat Intelligence, investigating as of 2026-11-09, independently says threat actors tampered with installers and updaters on SoftwareOK's official download and update channel"
  (low confidence) The Microsoft post says 'As of November 9, 2026, Microsoft Threat Intelligence investigated ... Microsoft identified that threat actors tampered with installers and updaters', but never states independence, and its References section lists 'AhnLab ASEC. Software Supply Chain Attack via the Official SoftwareOK Website' plus two X threads and EnterProtect. The 9 November date predates ASEC's 25 November post, which supports separate investigation, but 'independently' is the entry's characterisation. Fix: drop 'independently' or write 'from its own Defender telemetry'.
  class: attribution

### F11 Editorial / less-is-more flags

#5 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · claim 158263e0fb · "record 2026-12-03T04:14:35Z summary: '... a separate native backdoor that reinstalling the utility does not remove.'"
  Check 10(d): the section of that date says the Python tool's persistence means 'closing or replacing the utility does not remove it' and that a native backdoor followed on some devices, but never says the native backdoor survives reinstallation (that is in the Defender takeaway line and the Microsoft post). The fact is true per the post; the record summary states more than its section. Fix: add the sentence with the Microsoft citation to the section, or trim the record summary.

#6 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · "(pre-existing) sourcing_note: '... Red Hat's errata pages print Issued 2026-12-01 for RHEL 9 and RHEL 10, while its Security Data API lists 2026-12-02 for RHEL 9; the entry uses the errata dates.'"
  (pre-existing) The sourcing_note runs to four sentences and ends with composition rationale ('the entry uses the errata dates'); the contract is two sentences of provenance. The date discrepancy it records is real (errata Issued 2026-12-01, Security Data API 2026-12-02 for RHEL 9) and can be shortened to one clause.

### F17 Classification missing or inconsistent

#4 · 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · "(low confidence) classification: {reliability: B, credibility: 1}; sourcing_note: '... SoftwareOK's release notes ... contradicts ASEC's account of Q-Dir 12.84 and 12.85.'"
  (low confidence) Credibility 1 (confirmed by independent sources, consistent with other information) sits beside the entry's own statement that the vendor's release notes contradict ASEC on two of the five listed versions, and the Microsoft post cites ASEC in its references and covers Q-Dir 12.83.0 by name only. Two sources corroborate the core event, but 2 fits the unresolved vendor contradiction better.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 5)

Coverage: no missed angle found (the five borderline-drops in the run record are reasoned; the Swiss wastewater-plant account is the nearest call but has no vector, actor or behaviour to act on)
Claims: 39 in scope, 39 with a verdict row (F3 3, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  claim_id: 7be8d2c5a3
  url_or_quote: "downloads the legitimate 7-Zip console extractor and a package holding a Python runtime and a remote-access tool ... ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/))"
  summary: "ASEC's Table 2 reads '7zr.exe | Legitimate 7-Zip tool to decompress files' and the text 'the downloaded 7zr.exe is a legitimate 7-Zip tool to decompress files'; the page has no 'console' or command-line wording (grep for console, command-line, command line returns nothing). The qualifier is Microsoft's ('7zr.exe, a legitimate reduced command-line extractor'), so it is cited to the wrong page. Fix: drop 'console' or say 'a legitimate 7-Zip extractor', or attribute the command-line wording to the Microsoft post."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  claim_id: 345af17a81
  url_or_quote: "(low confidence) **Defender takeaway:** treat every host that ran an affected installer or updater as compromised: isolate it, remove the Python tool and its startup entry, check separately for the native backdoor and rotate its credentials from a clean system, because reinstalling the utility removes neither ... ([Microsoft, 2026-12-03])"
  summary: "(low confidence) The cited Microsoft post conditions both steps: 'Isolate devices with confirmed backdoor execution using Microsoft Defender for Endpoint' and 'Where exposure is established, revoke sessions and rotate affected credentials from a clean system'. The entry drops those conditions and widens to 'every host that ran an affected installer or updater' under the Microsoft citation (the actions[0] item correctly keys isolation to a Python interpreter, Run value or task). Fix: scope the sentence to hosts where the tampered installer or its payload executed, or present the blanket stance as the entry's own conservative advice, not Microsoft's."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  claim_id: 3fe8f58d33
  url_or_quote: "(low confidence) Microsoft Threat Intelligence, investigating as of 2026-11-09, independently says threat actors tampered with installers and updaters on SoftwareOK's official download and update channel"
  summary: "(low confidence) The Microsoft post says 'As of November 9, 2026, Microsoft Threat Intelligence investigated ... Microsoft identified that threat actors tampered with installers and updaters', but never states independence, and its References section lists 'AhnLab ASEC. Software Supply Chain Attack via the Official SoftwareOK Website' plus two X threads and EnterProtect. The 9 November date predates ASEC's 25 November post, which supports separate investigation, but 'independently' is the entry's characterisation. Fix: drop 'independently' or write 'from its own Defender telemetry'."
- code: F17
  category: classification
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  url_or_quote: "(low confidence) classification: {reliability: B, credibility: 1}; sourcing_note: '... SoftwareOK's release notes ... contradicts ASEC's account of Q-Dir 12.84 and 12.85.'"
  summary: "(low confidence) Credibility 1 (confirmed by independent sources, consistent with other information) sits beside the entry's own statement that the vendor's release notes contradict ASEC on two of the five listed versions, and the Microsoft post cites ASEC in its references and covers Q-Dir 12.83.0 by name only. Two sources corroborate the core event, but 2 fits the unresolved vendor contradiction better."
- code: F11
  category: editorial-advisory
  entry: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  claim_id: 158263e0fb
  url_or_quote: "record 2026-12-03T04:14:35Z summary: '... a separate native backdoor that reinstalling the utility does not remove.'"
  summary: "Check 10(d): the section of that date says the Python tool's persistence means 'closing or replacing the utility does not remove it' and that a native backdoor followed on some devices, but never says the native backdoor survives reinstallation (that is in the Defender takeaway line and the Microsoft post). The fact is true per the post; the record summary states more than its section. Fix: add the sentence with the Microsoft citation to the section, or trim the record summary."
- code: F11
  category: editorial-advisory
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: "(pre-existing) sourcing_note: '... Red Hat's errata pages print Issued 2026-12-01 for RHEL 9 and RHEL 10, while its Security Data API lists 2026-12-02 for RHEL 9; the entry uses the errata dates.'"
  summary: "(pre-existing) The sourcing_note runs to four sentences and ends with composition rationale ('the entry uses the errata dates'); the contract is two sentences of provenance. The date discrepancy it records is real (errata Issued 2026-12-01, Security Data API 2026-12-02 for RHEL 9) and can be shortened to one clause."
```

## Retro

The Red Hat hydra JSON and ENISA API bodies are 20-240 KB single lines; the --grep window output is the only practical read, and a json.loads on the truncated fresh output failed, so the cached .url.txt had to be grepped instead.
lore.kernel.org is behind an Anubis proof-of-work wall on every transport, so the kernel announcement's own text could not be read; ENISA's mirror of the CVE record had to stand in for the affected-version check.
Change: have claim_ledger list the uncited cves[].affected and cves[].cvss halves of a cves[] row as separate claims with their owning page, so the fixed-version and score checks need no second hunt.
