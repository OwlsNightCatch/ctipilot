# review entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 5/5, updates 2/3, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-87902 — WordPress Core: unauthenticated page-template path traversal to conditional remote code execution, weaponised within a day (CVSS4.0 9.2)"
    5  headline: "WordPress's fix for a pre-auth file-inclusion bug is already outrun by a public Nuclei template and confirmed file-write attempts"
    6  summary: >
    7    WordPress Core versions 4.7.0 through 7.1.1 carry an unauthenticated path-traversal
    8    flaw in page-template resolution that lets a remote attacker include a chosen
    9    readable local PHP file outside the active theme, reaching code execution when the
   10    active theme has a top-level directory named with a "page-" prefix and the server
   11    exposes PHP's PEAR pearcmd.php entry point. WordPress shipped the fix on
   12    2026-09-22 (7.1.2, backported to every branch back to 4.7.37); within 24 hours
   13    Patchstack recorded confirmed file-write exploitation attempts and a named public
   14    Nuclei template, with traffic running at more than ten times the first evening's
   15    volume.
   16  discovered_at: "2026-09-24T04:30:00Z"
   17  updated_at: null
   18  event_date: "2026-09-22"
   19  run_id: 2026-09-24T0405Z-intel
   20  priority: critical
   21  immediate_action:
   22    title: "Patch every WordPress install to its branch's fixed release now — exploitation is already writing files to disk"
   23    action: >
   24      WordPress fixed CVE-2026-87902 on 2026-09-22 (7.1.2, with matching security
   25      backports on every branch back to 4.7.37), and within 24 hours Patchstack
   26      recorded confirmed pearcmd-based file-write exploitation attempts plus a
   27      named public Nuclei template now driving traffic at more than ten times the
   28      first evening's volume. Update to the branch-appropriate fixed release
   29      immediately. Where an update cannot land same-day, block traversal
   30      sequences in the `pagename` request parameter at the WAF/reverse-proxy
   31      layer (a real page slug never contains one) and disable
   32      `register_argc_argv` for web-facing PHP to break the pearcmd escalation
   33      path without yet fixing the underlying inclusion.
   34  tags: [vulnerabilities, rce, pre-auth, actively-exploited, poc-public, path-traversal]
   35  regions: [global]
   36  sectors: [public-sector]
   37  entities: ["product:wordpress-core"]
   38  techniques: [T1190, T1505.003, T1595.002]
   39  affected_products: ["WordPress Core"]
   40  cves:
   41    - id: CVE-2026-87902
   42      cvss: "9.2 (CVSS4.0)"
   43      epss: null
   44      type: path-traversal
   45      vector: zero-click
   46      auth: pre-auth
   47      status: [exploited, poc-public, patch-available, cisa-kev]
   48      affected: "4.7.0 – 7.1.1 (every branch from 4.7 onward)"
   49      fixed: "7.1.2 (7.1.x), with matching security backports on every other branch down to 4.7.37 — see the advisory's full per-branch table"
   50  sources:
        … 5 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 51-70
   71  closed_sources: []
   72  evidence:
        … 5 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 73-83
   84  verification: multi-source
   85  sourcing_note: "CVSS 4.0 9.2 is the score in WordPress's own GHSA advisory; Wordfence rates the flaw 8.1 (High). Patchstack confirmed active file-write exploitation on 2026-09-23."
   86  confidence: high
   87  references: []
   88  deep_dive: true
   89  deep_dive_category: web-app-rce
   90  org_triage: null
   91  classification:
   92    reliability: A
   93    credibility: 1
   94  watchlist_hit: false
   95  actions:
   96    - "Patch every WordPress install (any version from 4.7.0 through 7.1.1) to its branch's fixed release now; where same-day patching is not possible, block `pagename` values containing percent-encoded traversal sequences at the WAF/reverse-proxy layer and disable `register_argc_argv` for web-facing PHP."
   97    - "Check `/tmp` and `/var/tmp` on every WordPress host that was internet-reachable and unpatched since 2026-09-22 for unexpected `.php` files — their presence means a file-write attempt already succeeded and the host must be treated as compromised, not merely probed."
   98  updates:
   99  … 2026-09-27T13:28:04Z improvement internal: Mapping completeness: the entry's own analysis describes two behaviours the mapping omitted, both evidence-bound to sources it already cites. Attackers were observed writing a short tag that executes a shell command when the dropped file is accessed, and the campaign's first stage was reconnaissance probing against a harmless core file to build a vulnerable-host list, later commoditised in a named scanning template. Nothing in the analysis changed; only the retrieval layer was completed.
  110  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2026-87902 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
  118    - at: "2026-12-20T15:36:31Z"
  119      run_id: 2026-12-20T1406Z-audit
  120      type: correction
  121      summary: >
  122        Robert Ressl's write-up says no authenticated administrative action is involved and that the file
  123        inclusion can be turned into code execution; it does not itemise account, cookie, session or nonce
  124        requirements, name a lab image or state the privileges the code runs with, so those are withdrawn;
  125        Wordfence rates the flaw 8.1 (High), beside the CVSS 4.0 9.2 in WordPress's own advisory.
  126      fields: [body, sourcing_note]
  127  migrated_from: null
  128  ---
  129  
  130  CVE-2026-87902 is an unauthenticated path-traversal flaw in WordPress Core's page-template resolution that lets a remote attacker force `get_page_template()` to include a chosen, readable local PHP file from outside the active theme's directories ([WordPress Security Team, 2026-09-22](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-7hp8-65ch-5whp)). The request pairs two public query variables, `pagename` and `page_id`, which WordPress accepts from an anonymous form POST ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)) — Patchstack's observed traffic shows the same fields also work over a GET request, with POST later overtaking GET as the more common method ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)) — with no authenticated administrative action involved ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)). A valid `page_id` is what makes the request resolve to a real page at all: without one the query 404s and the vulnerable template-resolution code never runs, so the pairing is not padding but a load-bearing part of the chain ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)). WordPress's own slug sanitiser preserves percent-encoded octets while rewriting literal dots and truncating at literal slashes ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)), so a double-encoded traversal sequence reaches query processing with its percent-encoded octets still present, and the encoded separators are not treated as ordinary path separators at that point ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)); `get_page_template()` then calls `urldecode()` on the surviving value, turning the encoded characters into a live `../` sequence at the moment the template candidate is built, and the loader that resolves the final path checks only that the target exists, is readable and carries the expected suffix — never that the resolved path stays inside an allowed theme directory ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)). "The important distinction is between canonicalization and containment. Resolving a path with `realpath()` gives a normalized destination. It does not establish that the destination belongs to a directory the application intended to trust" ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)).
  131  
  132  Reaching code execution, not just file inclusion, needs two further conditions on top of the traversal itself: the active theme (parent or child) must contain a top-level directory whose name starts with `page-` — the advisory names the legacy Twenty Twelve and Twenty Fourteen themes and third-party themes Neve, Hestia and Sydney as examples — and a `.php` target file must exist on the server and be readable by the web server account ([WordPress Security Team, 2026-09-22](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-7hp8-65ch-5whp)). The demonstrated route uses PHP's PEAR `pearcmd.php` entry point, present by default in the official PHP Docker image and in cPanel installs on PHP versions before 8.5 ([WordPress Security Team, 2026-09-22](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-7hp8-65ch-5whp)); with `register_argc_argv` enabled, the query string reaches the included script as `$argv`, letting an attacker issue pearcmd's `config-create` action to write an attacker-chosen PHP file to `/tmp` or `/var/tmp` ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)), which Ressl says can be turned into remote code execution ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)). WordPress shipped 7.1.2 for the 7.1 branch on 2026-09-22 and backported the fix to every other branch back to 4.7.37, so no affected site needs a forced major-version jump to patch ([WordPress Security Team, 2026-09-22](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-7hp8-65ch-5whp)).
  133  
  134  Exploitation moved fast. The first requests hit Patchstack's sensors at 11:49 UTC on 2026-09-22, the same day the patch shipped, using the exact encoding the fix addresses — evidence the payloads were built from the patch diff, not an independent rediscovery ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)). What began as reconnaissance-only probing (pointing the inclusion at a harmless core file such as `wp-links-opml.php` to see if the host answers) escalated within a day into confirmed exploitation: "Attackers are now including `pearcmd.php` and using it to write PHP files to disk, and public scanning tooling for this CVE is in circulation" ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)). Some observed payloads write a harmless marker string consistent with building a vulnerable-host list; others write a short tag that executes a shell command on access. Traffic is now spread across a few hundred source addresses and running at more than ten times the first evening's volume, and it has been commoditised: "A named Nuclei template means this is no longer a handful of operators working from the patch diff. It is in general circulation and anyone can point it at a host list" ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)).
  135  
  136  **Detection:** the `pagename` and `page_id` parameters rarely co-occur in ordinary traffic, so their pairing at the site root or `/index.php`, combined with a `pagename` value carrying `%2e%2e` or double-encoded `%252e%252e`, is a low-noise signal to search web-access logs for. A `pagename` beginning with `templates%2f` or another `page-` prefixed directory name is a further tell, since the traversal has to continue a real directory before it can climb out of the theme. Any request containing `pearcmd`, `+config-show` or `+config-create` marks the escalation stages specifically. Host-side, an OPML or RSS-feed response returned from what should be a normal page URL confirms a stage-one probe worked even without further action, and any unexpected `.php` file in `/tmp` or `/var/tmp` means a file-write attempt already succeeded — treat that host as compromised, not merely scanned. **Triage:** a genuine WordPress page request never carries a `pagename` value with traversal syntax, and `pagename` plus `page_id` arriving together is itself anomalous, so both signals should carry a very low false-positive rate.
  137  
  138  **Defender takeaway:** patch every WordPress instance to its branch-appropriate fixed release now; where that cannot happen the same day, reject traversal sequences in `pagename` at the WAF layer and disable `register_argc_argv` for web-facing PHP, which breaks the pearcmd escalation path without yet fixing the underlying inclusion bug.
  139  
  140  ## Correction — 2026-12-20T15:36:31Z
  141  
  142  Robert Ressl's write-up says no authenticated administrative action is involved and that the file inclusion can be turned into remote code execution; it does not itemise account, cookie, session or nonce requirements, name a lab image or state the privileges the code runs with ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)). Wordfence rates the flaw 8.1 (High), beside the CVSS 4.0 9.2 in WordPress's own advisory ([Wordfence, 2026-09-22](https://www.wordfence.com/blog/2026/09/psa-critical-unauthenticated-path-traversal-vulnerability-patched-in-wordpress-core/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -85 +85 @@ verification: multi-source
sourcing_note: [-"CVSS4.0-]{+"CVSS 4.0+} 9.2 is the score in WordPress's own GHSA advisory; [-NVD's independent secondary CVSS3.1 assessment scores it 8.1 (High) — both are reported, the vendor's own CVSS4.0 figure leads the title per-]{+Wordfence rates+} the [-per-CVE-authority rule. NVD's automated SSVC exploitation flag ('none', timestamped 2026-09-22T16:56Z) predates Patchstack's 2026-09-23 confirmation of-]{+flaw 8.1 (High). Patchstack confirmed+} active file-write exploitation [-and is superseded by it."-]{+on 2026-09-23."+}
@@ -117,0 +118,9 @@ updates:
  {+- at: "2026-12-20T15:36:31Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Robert Ressl's write-up says no authenticated administrative action is involved and that the file+}
{+      inclusion can be turned into code execution; it does not itemise account, cookie, session or nonce+}
{+      requirements, name a lab image or state the privileges the code runs with, so those are withdrawn;+}
{+      Wordfence rates the flaw 8.1 (High), beside the CVSS 4.0 9.2 in WordPress's own advisory.+}
{+    fields: [body, sourcing_note]+}
@@ -121 +130 @@ migrated_from: null
… as the more common method ([Patchstack, 2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)) — with no [-account, cookie, session or nonce required-]{+authenticated administrative action involved+} ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)). A valid `page_id` is what makes the …
@@ -123 +132 @@ CVE-2026-87902 is an unauthenticated path-traversal flaw in WordPress Core's pag
… cPanel installs on PHP versions before 8.5 ([WordPress Security Team, [-2026-09-22](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-7hp8-65ch-5whp)) — the discoverer's own lab used the `wordpress:php8.3-apache` tag specifically ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/));-]{+2026-09-22](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-7hp8-65ch-5whp));+} with `register_argc_argv` enabled, the query string reaches the included script … write an attacker-chosen PHP file to `/tmp` or `/var/tmp` ([Patchstack, [-2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)) —-]{+2026-09-23](https://patchstack.com/articles/cve-2026-87902-attackers-started-probing-wordpress-sites-hours-after-the-patch/)), which Ressl says can be turned into remote+} code execution[-with the privileges of the PHP or web-server account-] ([Robert Ressl, 2026-09-22](https://ressl.ch/blog/cve-2026-87902-wordpress/)). WordPress shipped 7.1.2 for the 7.1 branch …
@@ -129,0 +139,4 @@ Exploitation moved fast. The first requests hit Patchstack's sensors at 11:49 UT

{+## Correction — 2026-12-20T15:36:31Z+}

{+Robert Ressl's write-up says no authenticated administrative action is involved and that … (64 words, whole in the current state above) … (High), beside the CVSS 4.0 9.2 in WordPress's own advisory ([Wordfence, 2026-09-22](https://www.wordfence.com/blog/2026/09/psa-critical-unauthenticated-path-traversal-vulnerability-patched-in-wordpress-core/)).+}
