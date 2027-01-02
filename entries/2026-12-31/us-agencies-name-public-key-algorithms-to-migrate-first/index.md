---
schema: 1
kind: policy
title: "US agencies list algorithms for accelerated migration; Windows, Chrome and Edge plan to drop P-256 CA trust in 2027"
headline: "Check public TLS chains for ECDSA P-256 CA keys ahead of planned Windows, Chrome and Edge distrust"
summary: >
  US agencies list algorithms to migrate on an accelerated timeline, including ECDSA P-256. Separately, Windows plans to remove trust in P-256 roots on 23 February 2027, and Chrome and Edge plan to stop trusting P-256 CA chains in March.
discovered_at: "2026-12-31T04:43:00Z"
updated_at: null
event_date: "2026-12-30"
run_id: 2026-12-31T0355Z-intel
priority: notable
immediate_action: null
tags: [policy, identity]
regions: [global, switzerland]
sectors: [public-sector]
entities: []
techniques: []
affected_products: []
cves: []
sources:
  - url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/"
    publisher: "NSA"
    date: "2026-12-30"
    role: primary
  - url: "https://csrc.nist.gov/projects/crypto-transitions"
    publisher: "NIST"
    date: "2026-12-23"
    role: corroborating
  - url: "https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md"
    publisher: "Microsoft Trusted Root Program"
    date: "2026-12-04"
    role: primary
  - url: "https://blog.google/security/keeping-https-connections-safe-in-chrome/"
    publisher: "Google Chrome"
    date: "2026-12-03"
    role: primary
  - url: "https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/"
    publisher: "Microsoft Edge"
    date: "2026-12-05"
    role: corroborating
  - url: "https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html"
    publisher: "BSI"
    date: "2026-12-18"
    role: corroborating
  - url: "https://www.bacs.admin.ch/de/26-tb-ki-kryptologie-de"
    publisher: "BACS"
    date: "2026-12-01"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Of the above, DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography are the most vulnerable and should be mitigated immediately"
    publisher: "NSA"
    source_url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/"
  - quote: "Microsoft will remove trust in ECDSA P-256 root certificates in the Microsoft Trusted Root Program."
    publisher: "Microsoft Trusted Root Program"
    source_url: "https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md"
verification: multi-source
sourcing_note: null
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
actions:
  - "Inventory every public TLS chain, root included, for ECDSA P-256 CA keys, and move any to another chain before 23 February 2027, Google Trust Services P-256 intermediates now; check whether applications relying on Windows certificate validation need a path to a public P-256 root."
updates: []
migrated_from: null
---

ODNI, ONCD, NSA, CISA and NIST advise migrating these to post-quantum cryptography on an accelerated timeline: DSA, deprecated Diffie-Hellman groups such as IKE groups 22 to 24, pairing-based cryptography, and elliptic curves other than P-384 and P-521, including P-256 and Ed25519. The first three should be mitigated immediately ([NSA, 2026-12-30](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)). NIST's page, revised on 30 December, marks curves under 384 bits disallowed after 31 December 2027 ([NIST, 2026-12-23](https://csrc.nist.gov/projects/crypto-transitions)). BSI's 18 December update advises replacing 256-bit curves and sees no acute danger ([BSI, 2026-12-18](https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html)); BACS asks critical-infrastructure operators to review their cryptographic foundations ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26-tb-ki-kryptologie-de)).

**Exposure:** Microsoft plans to remove trust in P-256 roots in Windows on 23 February 2027 ([Microsoft, 2026-12-04](https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md)). Chrome intends to stop trusting publicly rooted chains with a P-256 CA key from 15 March 2027; an update of 2026-12-11 says locally trusted private PKIs are not blocked ([Google Chrome, 2026-12-03](https://blog.google/security/keeping-https-connections-safe-in-chrome/)). Edge plans to stop trusting P-256 CA chains from the same date, including in WebView2 apps, and its post states no private-PKI exemption ([Microsoft Edge, 2026-12-05](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)). BSI asks Windows IT and application owners to check whether applications that rely on Windows for certificate validation need a path to a public P-256 root ([BSI, 2026-12-18](https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html)).

**Defender takeaway:** mitigate DSA, deprecated Diffie-Hellman groups (IKE 22 to 24 among them) and pairing-based cryptography immediately and start moving off P-256 and Ed25519 now ([NSA, 2026-12-30](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)). Google Trust Services plans to revoke its P-256 intermediates within 90 days of 3 December ([BSI, 2026-12-18](https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html)).
