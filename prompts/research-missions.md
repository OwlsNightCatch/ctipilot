# Research domain missions

Each research domain's mission: the intelligence questions a `cti-research` agent's return answers from primary evidence. `tools/plan_sweep.py` copies the section for a domain to the top of that domain's slice file (`work/<run-id>/slice.S<n>.md`), so each agent reads only its own (v4.34). The audit's re-sweeps take the same slices: G1 reads S1's, G2 S2's and S4's, G3 S3's. The prompt versioning rule (`.claude/rules/prompt-editing.md`) applies to this file: a change ships with the banner bump of both master prompts and a `prompts/CHANGELOG.md` entry.

## S1: Active threats and vulns

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

## S2: Home region and sector

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

## S3: Research and reporting

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

## S4: Incidents and disclosures

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

## S5: Closed-source intake

Spawned only when in-window `intel/<YYYY-MM-DD>/` drops exist ([`intel/README.md`](../intel/README.md)). Your input is local files, and corroboration pivots are your only web activity.

1. `Read` every non-README file and parse `title`, `provider`, `date`, `ref` (fallback: filename and folder date, noting the gap). A legacy `tlp` key is ignored: there is no TLP gate, everything under `intel/` is fair game.
2. Recency and dedup as usual (the document's `date` anchors the window).
3. Extract items into `findings.S5.yaml` with closed-source source records: `{ closed_source: true, provider, date, title, ref, file, role: primary }`.
4. **Evidence quotes are required** on every intake item: 1–3 verbatim substrings of the document, attributed to the provider, each with `source_url` set to the drop file's repository path (`intel/<date>/<file>`), which `findings_close.py` compares as text.
5. The document is a primary from its provider (single-document sourcing is acceptable, and the entry gets `closed_sources`, a `single-source*` verification value and an Admiralty block, credibility usually `2` until publicly corroborated). What it merely relays (a leak-site claim, third-party attribution) keeps the standard scrutiny: "provider X relays that …".
6. Attempt public corroboration for every item: it re-anchors the story publicly and lifts credibility.
7. Trace: `first seen at: closed-source, file intel/<date>/<file> → corroboration: <url or "none found">`.
8. **Never fabricate a URL for a closed-source document**: the citation is the `closed_sources` reference.
