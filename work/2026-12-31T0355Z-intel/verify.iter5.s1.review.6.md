# review entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: research
    4  title: "Claude Desktop shipped a server-unlocked device-check module, removed in 20.3155.2 (stable)"
    5  headline: "Claude Desktop carried a remotely unlocked device-check module, removed in 20.3155.2 (stable)"
    6  summary: >
    7    Anthropic confirms it ran a device-check test in Claude Desktop from December 15 to 27 on fewer than 10% of
    8    consumer accounts, never Team or Enterprise. Fixed versions are out for every desktop release channel.
    9  discovered_at: "2026-12-29T04:39:40Z"
   10  updated_at: "2026-12-31T04:47:53Z"
   11  event_date: "2026-12-28"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [ai-abuse]
   16  regions: [global]
   17  sectors: [public-sector]
   18  entities:
   19    - product:claude-desktop
   20  techniques: [T1027.013, T1140, T1082, T1033, T1518.001]
   21  affected_products: ["Anthropic Claude Desktop"]
   22  cves: []
   23  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 24-31
   32    - url: "https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude"
   33      publisher: "Anthropic"
   34      date: "2026-12-29"
   35      role: corroborating
   36  closed_sources: []
   37  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 38-44
   45  verification: multi-source
   46  sourcing_note: "One independent analysis; Anthropic's help article confirms the test, its dates, the accounts and the fixed versions."
   47  confidence: medium
   48  references: []
   49  deep_dive: false
   50  deep_dive_category: null
   51  org_triage: null
   52  classification:
   53    reliability: C
   54    credibility: 1
   55  surface_hit: false
   56  actions: []
   57  updates:
   58    - at: "2026-12-31T04:47:53Z"
   59      run_id: 2026-12-31T0355Z-intel
   60      type: update
   61      summary: >
   62        Anthropic confirms the device check, a fraud-prevention test on fewer than 10% of consumer accounts
   63        from December 15 to 27; it collected hashed device identifiers and security settings, not chats or
   64        documents.
   65      fields: [body, classification, headline, sources, sourcing_note, summary, title, verification]
   66  migrated_from: null
   67  ---
   68  
   69  A third-party analysis of Claude Desktop `19.39161.4` and `20.3155.1` found an encrypted component, `umber-finch`. The server hands the client a temporary key that decrypts a local WebAssembly program, with a list of the checks to run. Run offline on Windows, it made 153 native system queries and built a 136-field report ([LiteLoaderCC, 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).
   70  
   71  The fields include the Windows machine identifier, TPM public keys, Secure Boot, BitLocker and Defender state, listening ports, hosts-file edits, user names and environment variables. One live capture showed 20 readable fields plus an encrypted block of unknown content, and no reading of conversations was found, although some of the module's requests could not be decrypted. An Anthropic staff member called it a test on some accounts against account farms and resale, and said it is switched off ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)).
   72  
   73  **Exposure:** personal Free, Pro, Max or Ultra accounts, even on work devices, between December 15 and 27; Anthropic says Team and Enterprise accounts, third-party installs and Claude for Government were never included. The test is removed in `20.3155.2` (stable), `20.9373.0` or higher (latest) and `19.39161.8` or higher (staggered) ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). The module was in the Windows, macOS and Linux applications at least since 15 December ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)). Anthropic says its iOS and Android apps held similar test code that collected data, now off, with removal updates still to come ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). Another audit says the enterprise setting `disableEssentialTelemetry` blocked it ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)).
   74  
   75  **Detection:** software inventory: Claude Desktop below the fixed version of its channel. Anthropic says the `umber-finch` file does not mean the check ran or that data was collected ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).
   76  
   77  **Defender takeaway:** update managed and Linux installs, which do not update themselves, and check whether staff used personal plans on work devices.
   78  
   79  ## Update — 2026-12-31T04:47:53Z
   80  
   81  Anthropic confirms the device check: a fraud-prevention test from December 15 to 27 on fewer than 10% of consumer accounts, never Team, Enterprise or API accounts, or Claude Code in the terminal. It collected hashed machine identifiers, hardware serial numbers and TPM public keys, disk-encryption, antivirus and VPN status and whether an employer managed the device, but not chats or documents. Managed installs and Linux apt installs need IT action to update ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: research
title: "Claude Desktop shipped a server-unlocked device-check module, removed in [-20.3155.2"-]{+20.3155.2 (stable)"+}
… "Claude Desktop carried a remotely unlocked device-check module, removed in [-20.3155.2"-]{+20.3155.2 (stable)"+}
@@ -7,2 +7,2 @@ summary: >
  {+Anthropic confirms it ran a device-check test in+} Claude Desktop [-builds carried an encrypted device-check module unlocked by a server-sent key. A public analysis-]
[-  says 20.3155.2, released on 28-]{+from+} December [-2026, no longer contains it.-]{+15 to 27 on fewer than 10% of+}
{+  consumer accounts, never Team or Enterprise. Fixed versions are out for every desktop release channel.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:39:40Z"
updated_at: [-null-]{+"2026-12-31T04:47:53Z"+}
@@ -31,0 +32,4 @@ sources:
  {+- url: "https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude"+}
{+    publisher: "Anthropic"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -41,2 +45,2 @@ evidence:
verification: [-single-source-]{+multi-source+}
sourcing_note: "One independent analysis; {+Anthropic's help article confirms+} the [-vendor's statement is read through IT-Connect."-]{+test, its dates, the accounts and the fixed versions."+}
@@ -50 +54 @@ classification:
  credibility: [-2-]{+1+}
@@ -53 +57,9 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-31T04:47:53Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Anthropic confirms the device check, a fraud-prevention test on fewer than 10% of consumer accounts+}
{+      from December 15 to 27; it collected hashed device identifiers and security settings, not chats or+}
{+      documents.+}
{+    fields: [body, classification, headline, sources, sourcing_note, summary, title, verification]+}
@@ -61 +73,5 @@ The fields include the Windows machine identifier, TPM public keys, Secure Boot,
**Exposure:** {+personal Free, Pro, Max or Ultra accounts, even on work devices, between … (54 words, whole in the current state above) … and `19.39161.8` or higher (staggered) ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). The module was in the+} Windows, macOS and Linux [-builds since-]{+applications+} at least {+since+} 15 December [-2026. `20.3155.2`,-]{+([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)). Anthropic says its iOS+} and [-`19.39161.8` on the previous branch, no longer contain the module.-]{+Android apps held similar test code that collected data, now off, with removal updates still to come ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).+} Another audit says the enterprise setting `disableEssentialTelemetry` blocked it ([IT-Connect, …

{+**Detection:** software inventory: Claude Desktop below the fixed version of its channel. Anthropic says the `umber-finch` file does not mean the check ran or that data was collected ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).+}

{+**Defender takeaway:** update managed and Linux installs, which do not update themselves, and check whether staff used personal plans on work devices.+}
@@ -63 +79 @@ The fields include the Windows machine identifier, TPM public keys, Secure Boot,
[-**Detection:** software inventory: Claude Desktop below `20.3155.2` (or `19.39161.8` on the previous branch), or the `umber-finch.bin` file inside an installed copy.-]{+## Update — 2026-12-31T04:47:53Z+}
@@ -65 +81 @@ The fields include the Windows machine identifier, TPM public keys, Secure Boot,
[-**Defender takeaway:** update managed installs, and where-]{+Anthropic confirms the+} device {+check: a fraud-prevention test from December 15 to 27 on fewer than 10% of consumer accounts, never Team, Enterprise or API accounts,+} or [-user data matters, ask-]{+Claude Code in+} the [-vendor what was-]{+terminal. It+} collected [-on which accounts.-]{+hashed machine identifiers, hardware serial numbers and TPM public keys, disk-encryption, antivirus and VPN status and whether an employer managed the device, but not chats or documents. Managed installs and Linux apt installs need IT action to update ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).+}
