**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:46:55Z · ended_at=2026-12-11T05:53:30Z · duration_seconds=395

## Verification report: 2026-12-11T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- #4 F11 PAN-OS sourcing_note wording: reworded, but the new clause 'no national CERT other than CISA had issued an advisory on it' is false (CERT-FR CERTFR-2026-AVI-1716, 2026-12-10, names CVE-2026-0342): now F4, see findings
- #7 F4 nfs2root 'only': confirmed fixed; body now reads 'a fixed generic linux kernel for 26.04 LTS and 26.10 only', which matches the Ubuntu linux package rows (only 26.10 and 26.04 LTS Fixed)
- #8 F3 nfs2root section package names: confirmed fixed; linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0, linux-oracle-7.0 each show Fixed on 24.04 LTS noble
- #13 F3 nfs2root EUVD 'last updated on 2026-11-28': confirmed dropped; the four older-branch versions are on the EUVD record; nothing else in the entry's reader-facing text leans on 2026-11-28 (only an internal 2026-12-06 record summary mentions it, never rendered)
- #23 F3 FortiWeb summary 'not known to be exploited' / 'may allow': confirmed against the PSIRT sidebar (Known Exploited = No) and Summary text
- #24 F3 FortiWeb 'path traversal' on NCSC-CH clause: confirmed dropped; clause now matches NCSC-CH ('affected ranges begin at the CVE-2025-64446 fixed builds', summary 'actively exploited CVE-2025-64446')
- #25 F18 FortiWeb actions[0]: confirmed reduced to the versioned upgrade; but its 'every FortiWeb' scope is unsupported (new F14)
- #26 F11 FortiWeb citation-list wording: confirmed fixed; summary, body and sourcing_note state what the two sources say

### F4 Unsupported / hallucinated facts

#1 · 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · claim 3dccfb6248 · "as of that date no national CERT other than CISA had issued an advisory on it"
  CERT-FR (ANSSI, a national CERT) published CERTFR-2026-AVI-1716 on 10 December 2026 (https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1716/; page 'Date de la première version: 10 décembre 2026', affected list 'PAN-OS versions 12.2.0 antérieures à 12.2.4-h5' etc.) and it names CVE-2026-0342: 'Palo Alto Networks indique que la vulnérabilité CVE-2026-0342 est activement exploitée.' So the sourcing_note's absence claim is false. Fix: drop the clause, or say CERT-FR's advisory of 2026-12-10 (CERTFR-2026-AVI-1716) restates the vendor's exploitation report (and add it to sources[] as corroborating); the first sentence 'the vendor advisory is the only source for the exploitation report' still holds because CERT-FR attributes it to Palo Alto Networks.
  class: scope

### F14 Quantifier without source

#2 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim a922ce2437 · "Upgrade every FortiWeb to 8.0.6, 7.6.10, 7.4.14 or 7.2.13."
  The PSIRT table (https://fortiguard.fortinet.com/psirt/FG-IR-26-280) names only affected ranges: 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.12 and 7.2.12, each with its 'Upgrade to ... or above' build; NCSC-CH says 'The affected ranges begin at the CVE-2025-64446 fixed builds', so builds below those are not in scope of this flaw. 'every FortiWeb' is a scope word no cited page supports and tells an operator on an unlisted build to jump to a fixed branch build. Fix: 'Upgrade each FortiWeb on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.12 or 7.2.12 to 8.0.6, 7.6.10, 7.4.14 or 7.2.13 respectively.'
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 0)

Coverage: no missed angle found in this shard (PAN-OS, F5 APM, IIS, FortiWeb, Fortinet CVE-2026-147577 are covered; NetScaler CTX697390 was a recorded borderline drop)
Claims: 53 in scope, 53 with a verdict row (F14 1, F4 1, ok 51)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw
  claim_id: 3dccfb6248
  url_or_quote: "as of that date no national CERT other than CISA had issued an advisory on it"
  summary: "CERT-FR (ANSSI, a national CERT) published CERTFR-2026-AVI-1716 on 10 December 2026 (https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1716/; page 'Date de la première version: 10 décembre 2026', affected list 'PAN-OS versions 12.2.0 antérieures à 12.2.4-h5' etc.) and it names CVE-2026-0342: 'Palo Alto Networks indique que la vulnérabilité CVE-2026-0342 est activement exploitée.' So the sourcing_note's absence claim is false. Fix: drop the clause, or say CERT-FR's advisory of 2026-12-10 (CERTFR-2026-AVI-1716) restates the vendor's exploitation report (and add it to sources[] as corroborating); the first sentence 'the vendor advisory is the only source for the exploitation report' still holds because CERT-FR attributes it to Palo Alto Networks."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: a922ce2437
  url_or_quote: "Upgrade every FortiWeb to 8.0.6, 7.6.10, 7.4.14 or 7.2.13."
  summary: "The PSIRT table (https://fortiguard.fortinet.com/psirt/FG-IR-26-280) names only affected ranges: 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.12 and 7.2.12, each with its 'Upgrade to ... or above' build; NCSC-CH says 'The affected ranges begin at the CVE-2025-64446 fixed builds', so builds below those are not in scope of this flaw. 'every FortiWeb' is a scope word no cited page supports and tells an operator on an unlisted build to jump to a fixed branch build. Fix: 'Upgrade each FortiWeb on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.12 or 7.2.12 to 8.0.6, 7.6.10, 7.4.14 or 7.2.13 respectively.'"
```

## Retro

The Fortinet PSIRT sidebar (Known Exploited, Discovered, CVSS) is in the cached raw html only; the claim passages pointed at the table, so each such claim needed a raw-page grep. A sidebar field extraction in the cache would save the WebFetch.
Several passages pointed to an unrelated page (MSRC passage for the PLUME key-stealer sentence); the page walk was faster than the pointers for those.
For absence claims about national CERTs ('no national CERT had issued an advisory') the scope offers no check; cert-fr avis-recent, cert-eu recent and ncsc-csh recent in one call would settle them.
