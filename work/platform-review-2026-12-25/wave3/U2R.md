# U2R: independent check of the ten rewrites and the budget

I read each published entry whole, then its rewrite. I compared the two texts, not the source pages. "Lost" means that the fact stands in no part of the rewrite and in no field the entry keeps (`title`, `headline`, `cves[]`). I checked each loss with a text search.

## The answer in short

- **The direction is right.** All ten rewrites are faster to use than the originals. The decision is easier to find in every one.
- **"Nothing lost" does not hold.** Eight of ten lose at least one fact that changes a decision or a detection. Most are one clause long. SIG loses nothing that matters. PaperCut loses emphasis, not the fact itself.
- **No number was changed and no fact was invented.** Six rewrites state something more strongly or more widely than the original. The lane's script compares tokens, so it cannot see a dropped condition or hedge.
- **The budget is close.** Summary, `immediate_action`, routine and action bounds are right. Main analysis for notable, high and critical, the Detection line and the update section are 10 to 40% too tight. The takeaway bound is far too loose.
- **The proof has a gap.** No rewritten entry is a multi-stage campaign or a large advisory. The highest counts in the ten are 10 techniques and 6 CVE records. Since October 43 threat and incident entries map 12 or more techniques, and 19 further entries carry 8 or more CVEs.

## The ten pairs

| Pair | Lost that matters | Added or stronger | Readability | Verdict |
|---|---|---|---|---|
| Cisco ASA/FTD | DefaultWEBVPNGroup. Which hot fix fits which hardware. Build numbers in the action | "Censys says" gone from the summary | One sentence hard to parse, Detection too thin | **fix** |
| PaperCut | The warning that the 10 December releases are not enough (only implied by the version range) | None | Good. Detection is one sentence of 72 words | **fix**, one clause |
| NetScaler | "No workaround". The localhost Host header on port 9771. Three affected features | None | Second paragraph dense, one list of 57 words | **fix** |
| STARFACE | Upgrade target version 11. The condition on cloud systems | Cloud systems called shielded without the condition | Good, one broken apposition in the note | **fix** |
| Ivanti ITSM | Review window from 17 December. Expiry date of planted secrets. Cloud-hosted source addresses | None | Detection is compressed | **fix** |
| DEUTZ SerDia | The condition for rotating credentials. The hedge behind the headline | Rotation on every host instead of hosts with payloads | Good | **fix** |
| Vite | What the implant's inbound traffic looks like. How to find exposed servers | "load a Havoc Demon implant". A citation on advice that had none | Good, some machine rhythm | **fix** |
| Redis | That Redis's post has no key steps. Customer databases not reached. First stage. The approval gate | "partial" checks became plain checks | Detection opens without saying what to look for | **fix** |
| SIG Geneva | Nothing that changes a decision | None that matters | "would have exploited" is odd English. The takeaway has no addressee | **keep**, two wording edits |
| Bedag | Whether data left eFJ2 is open | "hit Bedag on 2026-12-11" (the original says announced) | Good | **fix**, one clause |

## Quoted problems

### 1. Cisco ASA and FTD
- **Lost, exposure.** Original: "all tunnel groups, DefaultRAGroup and DefaultWEBVPNGroup included". The rewrite never names DefaultWEBVPNGroup. Its update section names only DefaultRAGroup. A reader who checks the named groups can call a device safe that is not.
- **Lost, fix.** Original: "10.1.1-F-2 on Secure Firewall 200 Series or 10.1.1-E-1 on other platforms". The report says the build list stands in `cves[]`. The field lists both builds without the hardware split.
- **Lost, fix.** The action now sends the reader to a table in an advisory. The field for the exploited CVE-2026-131524 points to a different advisory ("Cisco's September 2026 security hardening advisory"). A reader sees two answers and no build number for this CVE. Put the builds back into the action. It stays under 60 words.
- **Hard to parse.** "Of these five flaws, the September 2026 hardening releases fix only this one." No five flaws were introduced before it. Better: "The September 2026 hardening releases fix only CVE-2026-131524, not the four companion flaws."
- **Ambiguous.** "says version 1.1 of Cisco's advisory of 2026-12-17". The advisory is of 16 December and was revised on the 17th.
- **Too thin.** The Detection line names logs and no sign. The original at least said "there is no behaviour-specific hunt". Here the absence is information: the reader must do an open assessment.

### 2. PaperCut
- **Weakened.** Original: "26.0.7 and 25.0.14 do not include all the fixes". A team that updated on 10 December believes that it is done. The report files this under "stands in a field", but `cves[]` is empty. Add to Exposure: "The 10 December releases 25.0.14 and 26.0.7 are not enough."
- **Repetition.** "Block internet access" stands in headline, summary, immediate action, first action and takeaway. The takeaway could go.
- **Order.** "Move version 24 and earlier to 26 now" stands behind "until 26.0.8 or 25.0.15 is installed". Add "and keep it blocked", because version 26 today is still vulnerable.

### 3. NetScaler
- **Lost, decision.** Original: "The bulletin names no exploitation, proof of concept or workaround". The rewrite never says that there is no workaround. A responder who cannot patch today needs that.
- **Lost, detection.** Original: it "trusts requests carrying a localhost Host header". That is the one concrete network sign of the public exploit. Add it to Detection next to port 9771.
- **Lost, exposure.** Original lists "DHCP client, LLDP, SASP, HA, cluster net profiles". The rewrite says "such as CGNAT, NAT64, tunnels, DHCP client and HA". The `cves[]` field says only "one of the affected datapath features". Put the full list into that field.
- **Too dense.** "Three groups of memory flaws need no privileges and carry potential remote code execution, each on its own configuration" followed by three semicolon parts. Three bullets would read in half the time.

### 4. STARFACE
- **Stronger claim, exposure.** Original: "STARFACE cloud systems without their own public address were largely shielded by the proxy". Rewrite: "The proxy in front of STARFACE's cloud largely shielded systems there". The condition is gone. A customer whose cloud system has a public address now reads that it was shielded.
- **Lost, fix.** Original: "isolating them and upgrading to STARFACE 11". Rewrite: "keep such a system offline and upgrade it". Say to what.
- **Minor.** "ports 80 and 443" left the action. The missing CVE id is also worth one clause in the note, because a vulnerability scanner may not report the flaw.
- **Broken sentence.** "The attack path is Fluxpunkt's analysis, a STARFACE module vendor." The analysis is not a vendor.

### 5. Ivanti cloud ITSM
- **Lost, window.** Original: "review activity from at least 2026-12-17, earlier where logs allow". The rewrite gives 17 December only for added credentials and says that sign-ins began on 18 December. A reader starts the sign-in review a day late.
- **Lost, detection.** Original: "the verified secrets were set to expire in December 2028". That is a direct filter for planted secrets. The report calls it no decision. I disagree.
- **Lost, detection.** The main wave came "from cloud-hosted addresses". Three of six mailbox search terms (secret, SQL, connection string) are gone too.
- **Hard to parse.** "successes from unseen addresses, invalid-secret failures before a success, several sources on one application". Four log sources share one paragraph of 79 words.
- **Repetition.** The update section repeats the attack chain of the main analysis almost whole. It should carry only the change: all customers count as affected, and on-premises customers must act.

### 6. DEUTZ SerDia
- **Lost condition, action.** Original: "on any host that received the payloads rotate browser-stored, cloud, Git and SSH credentials". Rewrite: "Find every host with SerDia", then remove, check and rotate. That orders rotation on clean hosts too.
- **Headline without support.** The headline still says "Microsoft says an agentic framework automated all or part". The body and note no longer mention it. The hedge ("do not prove an agentic framework directed the operation") is gone. Cut it from the headline and title, or keep one sentence.
- **Minor.** Original: "Explorer launches the executable". The rewrite explains only the script files.

### 7. Vite
- **Lost, detection.** Original: "any POST to a path ending in a hidden suffix is inflated and run as JavaScript inside the dev server". The rewrite says that the victim makes no outbound connection, then does not say what is visible instead. Inbound POST requests to a dev server are the network sign.
- **Lost, exposure.** Original: "an asset inventory of node processes serving a dev server on a non-loopback address". That is how a team finds its exposed servers. The rewrite gives no way.
- **Minor.** The original names the user's and root's authorized_keys, and interrupt and terminate signals. The rewrite drops root and terminate.
- **Stronger claim.** Original: a loader "meant to unpack and inject a Havoc Demon implant". Rewrite: "load a Havoc Demon implant".
- **Citation moved.** The first Detection sentence was uncited advice. The rewrite cites ENISA EUVD for it, encoded line breaks included. A verifier must check that on the page.
- **Repetition.** Sudoers, authorized_keys and privileged containers stand in the action and in Detection.

### 8. Redis
- **Lost, action.** Original: Redis's post "carries no key steps on the page as of 2026-12-18, so take them from Redis". The one customer step is a key swap. The reader now goes to the post and finds nothing.
- **Lost, exposure.** Original: Redis "found no attacker access to the systems that run customer databases". The rewrite mentions stolen backups of 26 databases and leaves a Redis Cloud customer without an answer.
- **Lost, mechanism.** Original: the attacker "reached a service it uses to manage software test results and used a compromised access key to read stored credentials". The report removed it as a date. It is the first known step, one day before the workflows.
- **Lost, control that worked.** Original: workflows in three repositories never ran "because GitHub held them for approval and none was approved". For a GitHub owner this is the most useful line of the entry.
- **Dropped hedge.** Original: Aikido and StepSecurity "ran partial checks of public releases through 2026-12-16". Rewrite: they "found no public release traceable to the attacker".
- **Too thin.** "in your own GitHub estate, audit-log and workflow-run records" names no event. Say: new workflow files pushed by an account that does not normally edit them, or whatever the sources support.

### 9. SIG Geneva
- **Odd English, twice.** "attackers would have exploited a flaw in an online form". It copies the French conditional. Write "reportedly exploited".
- **No addressee.** "expect messages that quote real customer and contract numbers, and brief staff and customers before they arrive". The original names who: a utility or portal that runs a customer-facing online form.
- **Repetition.** The count and the online form stand in the main analysis and again in the section.

### 10. Bedag
- **Lost, status.** Original on eFJ2: "whether data left and when the digital services return are open". The rewrite keeps only "no return date". Its other statements on data are about Bedag. Five of the six cantons are not Bern and need their own answer.
- **Changed date meaning.** Original: "announced an AI-supported cyberattack on 2026-12-11". Rewrite: "A cyberattack hit Bedag ... on 2026-12-11".
- **Headline without support.** The headline says "AI-supported". The body no longer does.

## Does it read like a person wrote it

Mostly yes. Summaries, takeaways, triage lines and actions read like a colleague's note, better than the originals. Three habits read like compressed machine text:
1. Detection lines as one long chain of semicolons (PaperCut 72 words, STARFACE 66, Ivanti 79). The rule "a list item counts as one sentence" hides it from the gate. The site's bullets would fix it.
2. References to things not yet introduced ("these five flaws", "the collector path", "the attacked SVM").
3. Actions with four to six tasks in one string (Ivanti, STARFACE, Vite). An analyst cannot tick off a sixth of an action.

Abbreviations fit this audience. "SVM" is the exception. Say once that it manages the instances of an SDX appliance.

## The bounds

| Part | U2 | My value | Why |
|---|---|---|---|
| Summary | 45 | 45 | All ten use 31 to 45 words and work |
| `immediate_action` | 45 | 45 | Right |
| Main, routine | 100 | 100 | SIG needs 59, Bedag about 95 after the fix |
| Main, notable | 200 | **220** | With the lost facts back, DEUTZ, Redis and Vite land at about 195 to 210. All three would sit at the bound |
| Main, high and critical | 250 | **280** | Four of five fit in 250 after the fix. Ivanti needs about 270 |
| Detection line | 80 | **110** | Ivanti stands at 79 with facts missing. Above 40 words it must be a list |
| Exposure line, Triage line | 80 | 80 | Largest rewrite is 63 |
| Defender takeaway | 80 | **40** | Largest rewrite is 35. The bound of 80 invites a second copy of the actions |
| Update section | 60 | **80** | Enough for a delta with one new detection fact. Vite's needs about 70. The median section since October has 138 by the lane's count |
| One action | 60 | 60 | Right, plus "one task per action". Split instead of raising |
| Sourcing note | 35 | 35 | Largest rewrite is 25. Keep the room for a hedge such as DEUTZ's |
| Sentence | 40 | 40 | A semicolon chain of more than three parts should count as a list and be one |

The estimates for "after the fix" are mine, from the clauses quoted above.

**Hold the FAIL line at 1.5 times.** The labels are the part that responders use, and they carry the pressure. Without any shortening, the four labels alone exceed the U2 main bound in 143 of 373 entries since October (38%). The rewrites cut the labels to about 51% of their length and lost facts there. I scaled every entry's labels to 55% and added 60 words of narrative: 57 of 373 still exceed the U2 bounds, 32 exceed mine.

### Classes that the budget would hurt

1. **Campaign with several stages.** The clearest problem, because 36 of them are `notable` and get the smaller budget. In the same scaled test 10 of the 43 threat and incident entries with 12 or more techniques exceed the U2 bounds, 2 exceed mine. Example: the Gentlemen affiliate intrusion (2026-11-15, notable). Every stage has its own telemetry (KDC downgrade, null sessions, GPO in SYSVOL, `node.exe` parentage), and its four labels take most of 200 words even when cut hard. Rule: one list item per stage in Detection, 25 words each, and 80 words more on the main bound.
2. **Incident with a long timeline and an action for every tenant.** Example: ConnectWise Cloud Backup (2026-10-18, high): 256 words of Detection, seven sections and tokens valid for 90 minutes. It has to be cut, but 80 words of Detection cannot hold sign-in, audit and Graph logs with their blind spots. Same extra as class 1. The timeline itself is no reason: old sections fold.
3. **Advisory with many CVEs.** Not a prose problem. In the scaled test 1 of 19 entries with 8 or more CVEs exceeds the U2 bounds. The condition per flaw belongs into `cves[].affected`. NetScaler shows the risk: the prose was cut because "it stands in a field", and the field did not hold it. Oracle December (27 CVEs) needs prose only for the exploited and the publicly exploitable flaw.

### Three rules to add before v4.159 ships

1. **"Stands in a field" must be true.** Before a version, build or condition leaves the prose, the field holds it completely, hardware split included. This failed for Cisco, NetScaler and PaperCut.
2. **Exceptions to "leave out what no source says".** Always keep: no workaround, no fix for a branch, a released update that is not enough, vendor instructions that are missing, and whether data left when that is open. P1 as written tells an agent to cut these.
3. **Title and headline shrink with the body.** A claim in the headline needs its sentence and hedge in the body. This failed for DEUTZ and Bedag.

A fourth point for the verifier: request V1 narrows F8 to missing facts that change a decision, which is right. Name one more case in it: a dropped condition, an "only if" or "without" that limits who is affected or who must act. STARFACE and DEUTZ failed there, and a token comparison cannot find it.

## Recommendation

Ship the budget with the changed bounds and the three rules. Correct the nine rewrites first if one of them becomes the worked example in `prompts/entry-template.md`. PaperCut with its one clause is the best candidate. Ask for two more proofs before the gate FAILs anything: Gentlemen (campaign) and ConnectWise (long incident).
