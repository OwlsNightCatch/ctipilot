**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:38Z · ended_at=2026-12-27T16:28:09Z · duration_seconds=1171

## Verification report: 2026-12-27T1406Z-audit (iter1.s4, role first)

### F3 Citation does not support the claim

#4 · 2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check · claim a844187659, 5e0f0c7c86 · "only where a second factor is required and self-registration is enabled / An attacker who knows a password can also replay a login token as a registration token"
  The page's condition is 'require a second factor and enable second factor self-registration'. 'Self-registration' alone reads as account self-registration, a separate feature the same page calls disabled by default (CVE-2026-156974), so a reader would wrongly conclude not exposed. The body sentence drops the condition altogether. Fix both: 'where a second factor is mandatory and second-factor self-registration is enabled' (and, if room, not when the victim's existing factor has a higher authentication level).
  class: scope

#7 · 2026-12-27/cve-2026-75604-next-js-on-windows-servers-path-traversal · claim ac8b143354 · "The flaw can lead to unauthenticated code execution where Next.js runs on a Windows file system."
  The advisory limits it to 'applications using Pages and App router without Cache Component'; the summary drops that condition and so claims every Next.js app on Windows. Add 'with the Pages Router or the App Router without Cache Components'.
  class: scope

#9 · 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232 · claim b73a8a8875 · "(CWE-287)"
  The sentence is now cited to Rapid7, whose page (read fresh and cached) carries no CWE id; no other cited cached page does either. Drop the CWE id or cite a page that states it.
  class: attribution

#10 · 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232 · claim d74200ca6b · "CVE-2026-62144 (Check Point CVSS 9.3; NCSC-NL CVSS v4 10.0)"
  The sentence cites only sk185152, which gives severity 'HIGH' and no CVSS number. Cite the Check Point blog table for 9.3 and https://advisories.ncsc.nl/2026/ncsc-2026-0264.html for 10.0.
  class: cvss

#12 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · claim 0e7d417a28, acaab65cdd · "Edge, Brave, Opera and Vivaldi carry their own version numbers, so check each against its vendor's notes. / because their version numbers differ from Chrome's"
  No cited page says other Chromium browsers have different version numbers: Help Net Security names none of them, and The Hacker News only says users are 'advised to apply the fixes as and when they become available'. Cite a vendor release note, or cut the version-number reason ('check each vendor's update for CVE-2026-87491').
  class: version

#15 · 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws · claim 11d6382221 · "a serializer the application switches before session_start()"
  GHSA-658j says the mismatch also arises between applications, pools, virtual hosts or CLI processes with different fixed INI settings: 'A runtime configuration change is not required'. The new cves[].affected narrows exposure to applications that switch at runtime. Write 'where session data is written and read with different serializers'.
  class: scope

#16 · 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws · claim e8dcd531d8 · "but only where Apache runs PHP in-process (mod_php) and a local `ErrorDocument 400` points to a PHP script"
  GHSA-6mvj: ErrorDocument 400 is the demonstrated path only: 'The underlying lifecycle problem is broader than malformed uploads or status 400' (PHP-backed ErrorDocument 500, virtual() rejection, mod_cache retry). Replace 'only ... 400' with 'demonstrated with a PHP-backed ErrorDocument 400'.
  class: scope

#17 · 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws · claim 8e54f9c6bb · "They fix 15 more flaws."
  Cited to GHSA-6mvj, which covers one flaw (CVE-2026-151113). The count matches the 17 December ChangeLog; cite https://www.php.net/ChangeLog-8.php.
  class: count

### F4 Unsupported / hallucinated facts

#1 · 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed · claim 492984ab95, e5fd65a8b3, 07b8cda136 · "on 25 December Adoptium took `api.adoptium.net` offline / Adoptium took api.adoptium.net offline on 25 December / taken offline on 25 December"
  Wrong date on body, summary and record summary. Adoptium's statement of 24 December 19:10 UTC already said it had taken the API offline (https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html, 25 Dec: 'confirmed the security incident yesterday evening ... and took its download API offline'; crypto.news and rescana.com agree), and Adoptium restored it on 25 December (adoptium.net PR #1606, merged 2026-12-25T10:19Z: 'the Adoptium API has been restored'). 25 December is the day the notice was read. Neither cited page (issue 4634, API URL now serving release JSON) carries it. Fix: 'taken offline on 24 December and restored on 25 December', cited to https://github.com/adoptium/adoptium.net/pull/1606 and a page quoting the 24 Dec statement; the sourcing_note's 'API notice of 25 December' should read as the notice read that day.
  class: date

#2 · 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed · claim 43b989b8ef, 07b8cda136 · "Adoptium has not said what it found, so an API that works is no statement that the builds are clean. / Adoptium has published no findings yet."
  False. On 25 December Adoptium posted that the API is back and that 'Our investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries', while still investigating (quoted on https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now from x.com/adoptium/status/2136389083517567181); its banner (adoptium.net PR #1606) says secrets rotated, investigation continuing. Replace both sentences with that dated statement and its limit (checks to date, investigation open; it does not address packages.adoptium.net or the marketplace listing).
  class: exploitation

#3 · 2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check · claim c71a0be0bf · "Five of the 14 flaws announced let an attacker take over a login or an account."
  Recount on the announcement gives at least seven: 135672 (own second factor, log in with it), 135680 ('log in to them as that user'), 156971, 156972 (set any user's password), 156975, 156976 ('log in as any user'), 156978 ('use it to log in as that user'); 156977 (PKCE code theft) arguably an eighth. Say 'Seven' or name the ones meant.
  class: count

### F5 Claims missing inline citation

#22 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 1054b9d2b3 · "Install the fixed Evolution 10 hotfix ... or, until then, apply the workaround in the CVE record: block /xpadmin/webauthn/api/"
  The hotfix and workaround facts come from the CVE record, which is neither in sources[] nor cited anywhere in the entry, and EUVD, CCB and CERT-FR carry neither 'hotfix' nor 'xpadmin'. Add https://www.cve.org/CVERecord?id=CVE-2026-146670 as a corroborating source for the fix data and cite it.
  class: uncited

#23 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 9eda2087f9 · "an Evolution 10 hotfix for each patch level, named in the CVE record and in Evidian advisory q009697"
  cves[].fixed rests on the CVE record, which the entry does not cite; add https://www.cve.org/CVERecord?id=CVE-2026-146670 to sources[].
  class: uncited

### F8 Needs more research

#5 · 2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check · "**Exposure:** the token flaw is open by default."
  The entry omits CVE-2026-135680 entirely: with the CAS issuer enabled, a website holding a service ticket can obtain tickets for other CAS applications 'and log in to them as that user'; no workaround is given. It changes who is exposed (CAS is common in education and public-sector SSO). Add one clause to the Exposure line (and the cves[] record).
  class: scope

#6 · 2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check · "second factors registered during a login by users who already had one"
  (low confidence) The Detection line misses the CVE-2026-156975 case the page describes, where the attacker guesses the token of a user registering a first mandatory factor. Say 'second factors registered during a login that the user did not start', or drop 'who already had one'.

#8 · 2026-12-27/cve-2026-75604-next-js-on-windows-servers-path-traversal · "and in web logs for path traversal sequences in request paths, backslashes included"
  (low confidence) The CVE record says the request supplies 'encoded Windows path separators', so a log search for literal backslashes misses it. Say 'URL-encoded backslashes (%5C) in request paths'.

### F9 Surface contradiction

#11 · 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232 · "the Management Server must be exposed directly to the internet with no Trusted-Clients (GUI-client IP allow-list) restriction"
  Contradicts Rapid7 ('requires network access to the Management Server and ... a Trusted Clients configuration that does not restrict GUI clients') and the corrected summary ('who can reach'). The correction calls them consistent but leaves the body saying internet exposure is required, so an internal attacker with network reach is read out. Reword the body sentence to 'reachable by the attacker' and attribute the internet case to Check Point.
  class: scope

#24 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · "on-premise in the listed range"
  Affected range '9.0.7.5 to 9.0.9.10' (EUVD, CCB) sits beside a fix named only as Evolution 10 (9.0.10.x) hotfixes, so an Evolution 10 operator may read the range as not affected. Say that the CVE record names hotfixes for Evolution 10 releases although the listed range stops at 9.0.9.10, and to apply them there too.
  class: version

### F11 Editorial / less-is-more flags

#14 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · "The version 153.0.8010.36 applies to Chrome only."
  The record summary states only one of the section's three statements (the seventh-zero-day-not-seventh-in-V8 correction and the per-vendor version check are missing). The body also has a stray space 'catalog)) .' introduced by this fire.

#18 · 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws · "CVE-2026-151113"
  The update's headline flaw is named in the text but not listed in cves[] although the record names cves (coverage_lookup: 'names it in its text without listing it'); add it. The record summary also omits the serializer change.

#19 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "a build missing from the urgent action until now."
  The section and change line ('which the list of fixed builds left out') narrate the entry's own edit; state the fact ('Windows Server 2016 and 2019 need 4.7.4152.0'). The correction is real: the earlier action listed no 4.7.x build.

#20 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Omaha and Douglas County ... ransomware ... data was stolen"
  The record summary omits the section's 4.7.4152.0 build, which is what the change line is about.

#21 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · "The takeaway had asked for more."
  Narrates the edit; cut it, the preceding sentence already states what Trellix asks.

### F13 Analytical link as fact

#13 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · claim d25a4036f3 · "that Google confirms is already being exploited via a crafted HTML page"
  (pre-existing) Google confirms exploitation but, per The Hacker News, 'has not disclosed any additional specific information related to how it's being weaponized'; the crafted HTML page is NVD's description of the mechanism. Split the sentence: exploited (Google); triggerable by a crafted page (NVD/NCSC-NL).
  class: attribution

### Verdict

NEEDS_FIXES (truth: 11, editorial: 5, advisory: 8)

Coverage: no missed angle found beyond the Temurin follow-up statements named in the F4 findings (whole-run checks belong to shard s1)
Claims: 106 in scope, 106 with a verdict row (F13 1, F3 10, F4 5, F5 2, ok 87, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: "F4"
  category: "hallucinated-fact"
  class: "date"
  entry: "2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed"
  claim_id: "492984ab95, e5fd65a8b3, 07b8cda136"
  url_or_quote: "on 25 December Adoptium took `api.adoptium.net` offline / Adoptium took api.adoptium.net offline on 25 December / taken offline on 25 December"
  summary: "Wrong date on body, summary and record summary. Adoptium's statement of 24 December 19:10 UTC already said it had taken the API offline (https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html, 25 Dec: 'confirmed the security incident yesterday evening ... and took its download API offline'; crypto.news and rescana.com agree), and Adoptium restored it on 25 December (adoptium.net PR #1606, merged 2026-12-25T10:19Z: 'the Adoptium API has been restored'). 25 December is the day the notice was read. Neither cited page (issue 4634, API URL now serving release JSON) carries it. Fix: 'taken offline on 24 December and restored on 25 December', cited to https://github.com/adoptium/adoptium.net/pull/1606 and a page quoting the 24 Dec statement; the sourcing_note's 'API notice of 25 December' should read as the notice read that day."
- code: "F4"
  category: "hallucinated-fact"
  class: "exploitation"
  entry: "2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed"
  claim_id: "43b989b8ef, 07b8cda136"
  url_or_quote: "Adoptium has not said what it found, so an API that works is no statement that the builds are clean. / Adoptium has published no findings yet."
  summary: "False. On 25 December Adoptium posted that the API is back and that 'Our investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries', while still investigating (quoted on https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now from x.com/adoptium/status/2136389083517567181); its banner (adoptium.net PR #1606) says secrets rotated, investigation continuing. Replace both sentences with that dated statement and its limit (checks to date, investigation open; it does not address packages.adoptium.net or the marketplace listing)."
- code: "F4"
  category: "hallucinated-fact"
  class: "count"
  entry: "2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check"
  claim_id: "c71a0be0bf"
  url_or_quote: "Five of the 14 flaws announced let an attacker take over a login or an account."
  summary: "Recount on the announcement gives at least seven: 135672 (own second factor, log in with it), 135680 ('log in to them as that user'), 156971, 156972 (set any user's password), 156975, 156976 ('log in as any user'), 156978 ('use it to log in as that user'); 156977 (PKCE code theft) arguably an eighth. Say 'Seven' or name the ones meant."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check"
  claim_id: "a844187659, 5e0f0c7c86"
  url_or_quote: "only where a second factor is required and self-registration is enabled / An attacker who knows a password can also replay a login token as a registration token"
  summary: "The page's condition is 'require a second factor and enable second factor self-registration'. 'Self-registration' alone reads as account self-registration, a separate feature the same page calls disabled by default (CVE-2026-156974), so a reader would wrongly conclude not exposed. The body sentence drops the condition altogether. Fix both: 'where a second factor is mandatory and second-factor self-registration is enabled' (and, if room, not when the victim's existing factor has a higher authentication level)."
- code: "F8"
  category: "needs-more-research"
  class: "scope"
  entry: "2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check"
  url_or_quote: "**Exposure:** the token flaw is open by default."
  summary: "The entry omits CVE-2026-135680 entirely: with the CAS issuer enabled, a website holding a service ticket can obtain tickets for other CAS applications 'and log in to them as that user'; no workaround is given. It changes who is exposed (CAS is common in education and public-sector SSO). Add one clause to the Exposure line (and the cves[] record)."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check"
  url_or_quote: "second factors registered during a login by users who already had one"
  summary: "(low confidence) The Detection line misses the CVE-2026-156975 case the page describes, where the attacker guesses the token of a user registering a first mandatory factor. Say 'second factors registered during a login that the user did not start', or drop 'who already had one'."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-27/cve-2026-75604-next-js-on-windows-servers-path-traversal"
  claim_id: "ac8b143354"
  url_or_quote: "The flaw can lead to unauthenticated code execution where Next.js runs on a Windows file system."
  summary: "The advisory limits it to 'applications using Pages and App router without Cache Component'; the summary drops that condition and so claims every Next.js app on Windows. Add 'with the Pages Router or the App Router without Cache Components'."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-27/cve-2026-75604-next-js-on-windows-servers-path-traversal"
  url_or_quote: "and in web logs for path traversal sequences in request paths, backslashes included"
  summary: "(low confidence) The CVE record says the request supplies 'encoded Windows path separators', so a log search for literal backslashes misses it. Say 'URL-encoded backslashes (%5C) in request paths'."
- code: "F3"
  category: "claim-not-supported"
  class: "attribution"
  entry: "2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232"
  claim_id: "b73a8a8875"
  url_or_quote: "(CWE-287)"
  summary: "The sentence is now cited to Rapid7, whose page (read fresh and cached) carries no CWE id; no other cited cached page does either. Drop the CWE id or cite a page that states it."
- code: "F3"
  category: "claim-not-supported"
  class: "cvss"
  entry: "2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232"
  claim_id: "d74200ca6b"
  url_or_quote: "CVE-2026-62144 (Check Point CVSS 9.3; NCSC-NL CVSS v4 10.0)"
  summary: "The sentence cites only sk185152, which gives severity 'HIGH' and no CVSS number. Cite the Check Point blog table for 9.3 and https://advisories.ncsc.nl/2026/ncsc-2026-0264.html for 10.0."
- code: "F9"
  category: "surface-contradiction"
  class: "scope"
  entry: "2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232"
  url_or_quote: "the Management Server must be exposed directly to the internet with no Trusted-Clients (GUI-client IP allow-list) restriction"
  summary: "Contradicts Rapid7 ('requires network access to the Management Server and ... a Trusted Clients configuration that does not restrict GUI clients') and the corrected summary ('who can reach'). The correction calls them consistent but leaves the body saying internet exposure is required, so an internal attacker with network reach is read out. Reword the body sentence to 'reachable by the attacker' and attribute the internet case to Check Point."
- code: "F3"
  category: "claim-not-supported"
  class: "version"
  entry: "2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day"
  claim_id: "0e7d417a28, acaab65cdd"
  url_or_quote: "Edge, Brave, Opera and Vivaldi carry their own version numbers, so check each against its vendor's notes. / because their version numbers differ from Chrome's"
  summary: "No cited page says other Chromium browsers have different version numbers: Help Net Security names none of them, and The Hacker News only says users are 'advised to apply the fixes as and when they become available'. Cite a vendor release note, or cut the version-number reason ('check each vendor's update for CVE-2026-87491')."
- code: "F13"
  category: "analytical-link-as-fact"
  class: "attribution"
  entry: "2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day"
  claim_id: "d25a4036f3"
  url_or_quote: "that Google confirms is already being exploited via a crafted HTML page"
  summary: "(pre-existing) Google confirms exploitation but, per The Hacker News, 'has not disclosed any additional specific information related to how it's being weaponized'; the crafted HTML page is NVD's description of the mechanism. Split the sentence: exploited (Google); triggerable by a crafted page (NVD/NCSC-NL)."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day"
  url_or_quote: "The version 153.0.8010.36 applies to Chrome only."
  summary: "The record summary states only one of the section's three statements (the seventh-zero-day-not-seventh-in-V8 correction and the per-vendor version check are missing). The body also has a stray space 'catalog)) .' introduced by this fire."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws"
  claim_id: "11d6382221"
  url_or_quote: "a serializer the application switches before session_start()"
  summary: "GHSA-658j says the mismatch also arises between applications, pools, virtual hosts or CLI processes with different fixed INI settings: 'A runtime configuration change is not required'. The new cves[].affected narrows exposure to applications that switch at runtime. Write 'where session data is written and read with different serializers'."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws"
  claim_id: "e8dcd531d8"
  url_or_quote: "but only where Apache runs PHP in-process (mod_php) and a local `ErrorDocument 400` points to a PHP script"
  summary: "GHSA-6mvj: ErrorDocument 400 is the demonstrated path only: 'The underlying lifecycle problem is broader than malformed uploads or status 400' (PHP-backed ErrorDocument 500, virtual() rejection, mod_cache retry). Replace 'only ... 400' with 'demonstrated with a PHP-backed ErrorDocument 400'."
- code: "F3"
  category: "claim-not-supported"
  class: "count"
  entry: "2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws"
  claim_id: "8e54f9c6bb"
  url_or_quote: "They fix 15 more flaws."
  summary: "Cited to GHSA-6mvj, which covers one flaw (CVE-2026-151113). The count matches the 17 December ChangeLog; cite https://www.php.net/ChangeLog-8.php."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws"
  url_or_quote: "CVE-2026-151113"
  summary: "The update's headline flaw is named in the text but not listed in cves[] although the record names cves (coverage_lookup: 'names it in its text without listing it'); add it. The record summary also omits the serializer change."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
  url_or_quote: "a build missing from the urgent action until now."
  summary: "The section and change line ('which the list of fixed builds left out') narrate the entry's own edit; state the fact ('Windows Server 2016 and 2019 need 4.7.4152.0'). The correction is real: the earlier action listed no 4.7.x build."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
  url_or_quote: "Omaha and Douglas County ... ransomware ... data was stolen"
  summary: "The record summary omits the section's 4.7.4152.0 build, which is what the change line is about."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical"
  url_or_quote: "The takeaway had asked for more."
  summary: "Narrates the edit; cut it, the preceding sentence already states what Trellix asks."
- code: "F5"
  category: "missing-citation"
  class: "uncited"
  entry: "2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated"
  claim_id: "1054b9d2b3"
  url_or_quote: "Install the fixed Evolution 10 hotfix ... or, until then, apply the workaround in the CVE record: block /xpadmin/webauthn/api/"
  summary: "The hotfix and workaround facts come from the CVE record, which is neither in sources[] nor cited anywhere in the entry, and EUVD, CCB and CERT-FR carry neither 'hotfix' nor 'xpadmin'. Add https://www.cve.org/CVERecord?id=CVE-2026-146670 as a corroborating source for the fix data and cite it."
- code: "F5"
  category: "missing-citation"
  class: "uncited"
  entry: "2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated"
  claim_id: "9eda2087f9"
  url_or_quote: "an Evolution 10 hotfix for each patch level, named in the CVE record and in Evidian advisory q009697"
  summary: "cves[].fixed rests on the CVE record, which the entry does not cite; add https://www.cve.org/CVERecord?id=CVE-2026-146670 to sources[]."
- code: "F9"
  category: "surface-contradiction"
  class: "version"
  entry: "2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated"
  url_or_quote: "on-premise in the listed range"
  summary: "Affected range '9.0.7.5 to 9.0.9.10' (EUVD, CCB) sits beside a fix named only as Evolution 10 (9.0.10.x) hotfixes, so an Evolution 10 operator may read the range as not affected. Say that the CVE record names hotfixes for Evolution 10 releases although the listed range stops at 9.0.9.10, and to apply them there too."
```

## Retro

The Temurin 25 December notice had no archived copy and the living API URL now serves release JSON, so settling it cost several searches; record the notice text (or an archive link) when a claim rests on a transient error page.
The scope's passages matched the Adoptium pages by word overlap but never pointed to Adoptium's own statements; a fire that adds 'has not said' or 'has published no findings' should search for them at composition time.
