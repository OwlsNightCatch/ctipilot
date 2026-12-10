# Spawn brief — S4

1. **Run:** `2026-12-10T0355Z-intel` · today is 2026-12-10, now 2026-12-10T04:00Z (UTC; the clock was cross-checked against an external Date header).
   `window_hours` = 74 · `developing_window_hours` = 96 · `gap_hours` = 72 (catch-up window: the signal of three days, worked exploitation-first; previous intel fire 2026-12-07T0356Z).
2. **Domain:** S4 — Incidents & disclosures
   **Slice:** `work/2026-12-10T0355Z-intel/slice.S4.md` (JSON twin `slice.S4.json`).
3. **Dedup:** `work/2026-12-10T0355Z-intel/prior_coverage_brief.research.md` (read it before fetching), `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel …` for any candidate, `coverage_lookup.py entity` for names. Never `prior_coverage.json` or `entities/registry.yaml`.
4. **Ledgers:** `work/2026-12-10T0355Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-10T0355Z-intel/claimed.tsv` (claim with `tools/claim.py` before drilling). Body cache on through `fetch_source.py --run 2026-12-10T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-10T0355Z-intel S4`.
5. **Watchlist tasking:** suppliers (the supplier watchlist is empty: the sweep is a no-op, send nothing for it)
6. **Extras for this fire:**
   - Catch-up window: three days of breach/ransomware/disclosure signal under the PD-11 breach gate. The slice's last section lists the home-country press sweep (45 headlines) and the victim-page changes; the active-threat watch query failed (upstream 503) — if you want it, re-run one `news-search` on the window's most-carried threat names yourself.
   - **Held backlog row:** AIM Consulting SA (Ticino MSP, Canobbio), listed by Aurora on 2026-11-26 with a client list the claimant says names a cantonal bank and public bodies — hold expires 2026-12-12. Run `ransomware-live search "AIM Consulting"` and one DE/IT/FR `news-search`; report whether AIM, a client or Ticino press has confirmed an intrusion (PD-6: a leak-site claim alone never ships).
   - **Re-checks of last fire's borderline drops** (reason and reopen: `coverage_lookup.py check $RUN_ID "<subject>"`): (a) LG Energy Solution production halt / LG CNS VDI breach — reopen on a stated access path, ransomware family or actor, a leak-site claim, or an LG CNS statement tying the VDI event to the plant shutdown; (b) Emperador leak-site claim on Nestlé — reopen on a Nestlé confirmation, a stated access path (Entra ID or guest-account abuse) or a Swiss public body named as affected. Run the one or two searches that test each and report only a moved fact.
