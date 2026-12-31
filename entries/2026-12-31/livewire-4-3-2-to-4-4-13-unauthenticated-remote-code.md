---
schema: 1
kind: vulnerability
title: "Livewire 4.3.2 to 4.4.13: unauthenticated remote code execution through paginated components"
headline: "Laravel Livewire: unauthenticated code execution through paginated components; upgrade to 4.4.14"
summary: >
  A Livewire flaw can let an unauthenticated attacker run PHP code on Laravel applications with a reachable
  paginated component. Versions 4.3.2 to 4.4.13 are affected and 4.4.14 fixes it; there is no workaround.
discovered_at: "2026-12-31T04:38:30Z"
updated_at: null
event_date: "2026-12-29"
run_id: 2026-12-31T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, default-config, patch-available]
regions: [global]
sectors: [public-sector]
entities: ["product:laravel-livewire"]
techniques: [T1190]
affected_products: ["Laravel Livewire"]
cves: []
sources:
  - url: "https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p"
    publisher: "Livewire"
    date: "2026-12-29"
    role: primary
closed_sources: []
evidence:
  - quote: "allowed an unauthenticated attacker to get the server to sign crafted data"
    publisher: "Livewire"
    source_url: "https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p"
verification: single-source
sourcing_note: "The project's own advisory is the only first-hand account found."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Upgrade every Laravel application on Livewire 4.3.2 to 4.4.13 to 4.4.14 or later."
  - "Where an application on those versions was reachable and may have been targeted before the upgrade, rotate APP_KEY and the database, mail and third-party credentials held in its configuration."
updates: []
migrated_from: null
---

Livewire, a Laravel component framework, let an unauthenticated attacker make the server sign crafted data that it later trusted as type information during a component update, so the attacker can create objects of arbitrary classes. With classes that ship with Laravel this can expose `APP_KEY` and configuration, read database records and run PHP code ([Livewire, 2026-12-29](https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p)). The advisory reports no exploitation.

**Exposure:** Livewire 4.3.2 through 4.4.13 with any reachable component using the `WithPagination` trait, components behind open registration included; no special configuration is needed. 3.x and 4.0.0 through 4.3.1 are not affected, and there is no workaround ([Livewire, 2026-12-29](https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p)).

**Detection:** PHP processes of the application that start shells or other programs.
