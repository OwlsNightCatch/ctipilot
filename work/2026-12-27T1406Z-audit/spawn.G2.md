# G2: incidents, ransomware, home region and policy (audit coverage re-sweep)

- Run id `2026-12-27T1406Z-audit`. Today is 2026-12-27, the audit started at 2026-12-27T14:06:12Z. `window_hours` 168 (2026-12-20T14:06Z to 2026-12-27T14:06Z), `developing_window_hours` 168.
- Domain: re-research the window's incidents **as if for the first time**, Switzerland and its public sector first: victim disclosures, regulator filings, authority notices, leak-site claims that need corroboration, policy and regulatory moves. Return everything that would clear PD-11 with discovery traces. The main agent compares your return with the store, so return a covered item only when an in-window fact is missing from its entry.
- Slices: `work/2026-12-27T1406Z-audit/slice.S2.md` and `work/2026-12-27T1406Z-audit/slice.S4.md`. S4 ends with the press sweep and the victim-page changes.
- Dedup: `work/2026-12-27T1406Z-audit/prior_coverage_brief.research.md`, then `python3 tools/coverage_lookup.py check 2026-12-27T1406Z-audit …` for each candidate, `entity "<name>"` for names. Never the full `prior_coverage.json` or the registry.
- Ledgers: `work/2026-12-27T1406Z-audit/url-liveness.tsv` for WebFetch reads, `tools/claim.py` before you drill an item. Close with `python3 tools/findings_close.py 2026-12-27T1406Z-audit G2`.
- Watchlist tasking: sector-lens and suppliers (both lists are empty).
- **Outages without an attacker are in scope since today** (operator order of 2026-12-27). An outage of an IT, cloud or telecom service clears the gate when no source states an attack, it hit a Swiss public body, a critical service in Switzerland (emergency numbers, hospital, telecom, energy, water, payments) or a service the constituency depends on, and a cited source states that it lasted an hour or more, that the public could not use the service or that an authority warned the public. The week's fires dropped such items under the old rule, so sweep the window for them in DE, FR and IT (`fetch_source.py news-search`). Start with the HUG (Geneva university hospital) outage dropped on 2026-12-22.
- Unswept stretch: 2026-12-27T03:55Z to 14:06Z. An item whose primary is dated there comes back as an item only when it clears the critical or high bar or touches the constituency, else as one `coverage_gaps` line with URL and date.
- Open backlog row, to re-check: Danfoss AK-SM 800A CVE-2026-129713. Read https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ fresh. Return the affected versions, the fixed version, the score, the exploitation wording and the revision table as claim rows.
- Watch items and drops to re-check, each with its reopen condition:
  - BTEE provider: the commune of Liddes and the Grand-Saint-Bernard tunnel (RTS, Le Temps, 2026-12-20): is every confirmed Swiss public victim on the BTEE entry?
  - Feratel Deskline (Austrian supplier): a Swiss public body named as affected.
  - tl Lausanne: a restoration notice, a vector or a changed customer instruction.
  - amendes.gouv.fr / ANTAI, HESPERIS (French interior ministry), Spain's DGT: a stated vector, product or authority statement.
  - European Commission staff-data access (reported 2026-12-23): a Commission or CERT-EU statement.
  - TPG / SwissPass, Sanatorium Kilchberg, BENU and McDrogerie: a stated vector or a public body among the victims.
  - Federal Parliament website restriction over the holidays (Blick): an authority source.
  - `ag-ch-medienmitteilungen` answers HTTP 473: try once, no more.
