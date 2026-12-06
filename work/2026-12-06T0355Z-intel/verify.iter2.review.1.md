# review entries/2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix.md against 716e72be01b910eda0e6918fca176f61a562b56a for 2026-12-06T0355Z-intel: current state and every change whole; collapsed: evidence 3/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "GL.iNet GoodCloud: an exploited cloud remote-management flaw installed malware on routers and Comet KVMs; the cloud fix does not clean infected devices, the vendor's firmware is the clean-up, and RemoteToHome finds that clean-up partial"
    5  headline: "GL.iNet GoodCloud exploited: the cloud fix leaves routers and KVMs infected; install the model's security firmware"
    6  summary: >
    7    GL.iNet says an unauthorized party exploited a vulnerability in its GoodCloud remote-management service, identified on 2026-11-20, to install malicious software on some GL.iNet routers and KVM devices; its notice, updated on 2026-11-26, names a message-authorization error in GoodCloud's MQTT service that let a client send management messages to other users' devices, and a separate AstroWarp flaw that ran management input as root commands even with AstroWarp off. The cloud fix does not remove malware already installed; the per-model security firmware removes the known files, and for a device with known or suspected access GL.iNet now advises reinstalling without keeping settings, as RemoteToHome, which manages many of these routers, does. On 2026-12-04 GL.iNet said the reverse-shell and other connections to a destination it lists between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation, so a session matching that destination, window and ports is on GL.iNet's word its own work, and RemoteToHome assesses that this use shows the cloud fix did not close the router flaw; the number of affected devices is still unknown.
    8  discovered_at: "2026-11-23T04:36:00Z"
    9  updated_at: "2026-12-06T04:19:02Z"
   10  event_date: "2026-11-20"
   11  run_id: 2026-11-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, cloud, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["incident:glinet-goodcloud-device-compromise-2026-11", "product:gl-inet-goodcloud", "product:gl-inet-comet-kvm", "product:gl-inet-gl-mt3000", "product:gl-inet-gl-mt6000", "product:gl-inet-gl-axt1800", "product:gl-inet-gl-mt2500"]
   18  techniques: [T1190, T1059.004, T1037.004, T1053.003, T1098.004, T1036.004, T1070.006, T1105, T1564]
   19  affected_products: ["GL.iNet GoodCloud", "GL.iNet Comet KVM", "GL.iNet GL-MT3000", "GL.iNet GL-MT6000", "GL.iNet GL-AXT1800", "GL.iNet GL-MT2500"]
   20  cves: []
   21  sources:
   22    - url: "https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20"
   23      publisher: "GL.iNet (Security Notice 2026-11-20)"
   24      date: "2026-11-20"
   25      role: primary
   26    - url: "https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/"
   27      publisher: "BleepingComputer"
   28      date: "2026-11-22"
   29      role: corroborating
   30    - url: "https://github.com/RemoteToHome-io/gl-security-incident-2026"
   31      publisher: "RemoteToHome Consulting"
   32      date: "2026-11-23"
   33      role: corroborating
   34    - url: "https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04"
   35      publisher: "GL.iNet (timeline and update, 2026-12-04)"
   36      date: "2026-12-04"
   37      role: corroborating
   38    - url: "https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/"
   39      publisher: "BleepingComputer"
   40      date: "2026-12-05"
   41      role: corroborating
   42  closed_sources: []
   43  evidence:
        … 3 evidence record(s) unchanged since 716e72be01b910eda0e6918fca176f61a562b56a, lines 44-52
   53    - quote: "We have confirmed that the activity matching these details was conducted as part of our investigation and remediation of this incident."
   54      publisher: "GL.iNet"
   55      source_url: "https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04"
   56  verification: multi-source
   57  sourcing_note: >
   58    GL.iNet is first-hand for the incident and the two flaws (notice revised 2026-11-23 and 2026-11-26) and for the connections it says were its own on 2026-11-20 and 2026-11-21; BleepingComputer examined recovered scripts and RemoteToHome examined routers it manages, both independent of the vendor, and RemoteToHome's reading that the router flaw stayed open after the cloud fix is its own assessment. GL.iNet says keeping settings during the update may retain unauthorized changes, which matches RemoteToHome's finding that the firmware clean-up is partial.
   59  confidence: high
   60  references: []
   61  deep_dive: false
   62  deep_dive_category: null
   63  org_triage: null
   64  classification:
   65    reliability: A
   66    credibility: 2
   67  watchlist_hit: false
   68  actions:
   69    - "Inventory every GL.iNet router and Comet KVM your organisation or its remote and branch users run, check each for signs of compromise and capture its process list, connections and firewall rules before the firmware upgrade restarts it, then install the security firmware for its exact model, because GL.iNet confirms exploitation, its cloud fix does not clean devices that are already infected and RemoteToHome says an upgrade of an infected KVM removes the evidence."
   70  updates:
   71  … 2026-11-29T14:43:26Z update: GL.iNet's revised notice names the cause, a GoodCloud MQTT message-authorization error plus an AstroWarp root command injection that worked with AstroWarp off, confirming RemoteToHome's reading; it raises the firmware minimums to 4.3.31 to 4.11.2, advises a reinstall without settings after known or suspected access, and is investigating older malware dated from September 2025.
   80    - at: "2026-12-06T04:19:02Z"
   81      run_id: 2026-12-06T0355Z-intel
   82      type: update
   83      summary: >
   84        GL.iNet said on 2026-12-04 that the reverse-shell and other connections to a destination it lists
   85        between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation, so
   86        a matching session is on its word not the attacker's. RemoteToHome assesses that this use shows the
   87        cloud fix did not close the router flaw, and GL.iNet's timeline lists security firmware for 10
   88        router models against a suspected infection path of the older malware.
   89      fields: [body, evidence, sources, sourcing_note, summary]
   90  migrated_from: null
   91  ---
   92  
   93  GL.iNet says it identified on 2026-11-20 a vulnerability in its cloud remote-management services that an unauthorized party exploited to access some GL.iNet routers and KVM devices and install malicious software; the cloud-side fix blocks new infections but does not remove malware from devices already infected ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)). GL.iNet's notice, updated on 2026-11-26, says GoodCloud's MQTT device-messaging service, deployed using EMQX, had a configuration error in message authorization that let a client send management messages to other users' connected devices, and that a separate AstroWarp/SD-WAN input-handling flaw could run management input as root commands on affected routers even with AstroWarp turned off; it is still determining the number of affected devices ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)).
   94  
   95  BleepingComputer found that the installer script replaces the netstat utility with a script that hides the attacker's server from connection listings ([BleepingComputer, 2026-11-22](https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/)). RemoteToHome Consulting reads the entry point as the router's GoodCloud client passing a value from a cloud message to the shell as root without checking it ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)). It also finds an older backdoor that may not be tied to the November attacks, and BleepingComputer reports files dated December 2025, so infection may predate 2026-11-20 ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026); [BleepingComputer, 2026-11-22](https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/)).
   96  
   97  GL.iNet lists security firmware per exact model (router minimums 4.3.31 to 4.11.2, latest stable advised) that removes the known malware even with settings kept, and advises a reinstall without settings where access is known or suspected ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)); the Comet KVM builds are 1.10.3 and, for the RMQ1, 1.8.7 ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)). RemoteToHome finds the clean-up partial and advises that reinstall for any device that shows a sign ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)).
   98  
   99  **Exposure:** GL.iNet routers and Comet KVMs that connected to GoodCloud; GL.iNet says a device that never connected was not exposed through this attack path ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)). RemoteToHome found the older backdoor on 51 GL-MT2500, GL-MT3000, GL-MT6000, GL-AX1800 and GL-AXT1800 routers it manages, on firmware 4.7.0 to 4.11.0 ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)).
  100  
  101  **Detection:** on the device, GL.iNet now points first to a community security check that examines files, startup entries, running processes and network connections ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)). RemoteToHome lists outbound `nc` sessions running an interactive shell (see Triage) and, surviving a restart, an empty state file in /etc dated 2026-11-20 or later on a router that does not use AstroWarp ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)).
  102  
  103  **Triage:** a router-initiated shell session to the destination GL.iNet lists, inside its 2026-11-20 19:13 UTC to 2026-11-21 12:57 UTC window and on its listed ports, is on GL.iNet's word its own investigation and remediation, a confirmation it limits to activity matching those details ([GL.iNet, 2026-12-04](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04)).
  104  
  105  **Defender takeaway:** find every GL.iNet router and KVM your organisation or its remote and branch users run, check each one and capture the process list, connections and firewall rules before any restart or upgrade, because some traces exist only in memory, then install the security firmware for the exact model and treat any device with a sign as compromised: reinstall with settings discarded, and rotate every key, password and VPN profile stored on it, removing its peers on the server side, because RemoteToHome says cleaning or reinstalling does not take back what a root shell could read ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)). For a KVM, also examine the computer it controls, which GL.iNet is still assessing ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)).
  106  
  107  ## Update — 2026-11-29T14:43:26Z   … unchanged since 716e72be01b910eda0e6918fca176f61a562b56a, 146 words, lines 107-110
  111  ## Update — 2026-12-06T04:19:02Z
  112  
  113  GL.iNet's timeline update of 2026-12-04 says that users reviewing device logs may see outbound investigation connections, reverse shells included, between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC from devices to a destination and ports it lists, that the activity matching those details was conducted as part of its investigation and remediation of the incident, that one of the listed ports was used for device repair, and that the confirmation applies only to the activity identified by those details; it adds that these connections may have raised false alerts in monitoring tools and that it should have communicated this earlier ([GL.iNet, 2026-12-04](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04)). BleepingComputer reports that GL.iNet has not explained how it initiated the connections, what commands it executed, how many devices it accessed or whether owners authorised it ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/)).
  114  
  115  BleepingComputer reports that RemoteToHome claims GL.iNet used the same AstroWarp/SD-WAN command injection the attackers used ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/)). RemoteToHome's page, last reviewed on 2026-12-05, assesses that this use shows the cloud fix did not close the router flaw: GL.iNet dates the cloud-side fix to 05:44 UTC on 20 November and its own commands ran as root through the router flaw from 19:13 UTC that evening, and on a router without the security firmware a command placed in the address field of a GoodCloud virtual_ip_info message still runs as root when it arrives through GoodCloud ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)). RemoteToHome also says the shells were unencrypted and open to anyone able to redirect the connection, as shown in its lab on 3 December, and kept redialling for days on routers that were not restarted ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)), and that it has found no evidence that third parties intercepted or hijacked them ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/)).
  116  
  117  GL.iNet's timeline also lists a security firmware release for 10 router models that addresses a suspected infection path associated with the older malware, and says it is still investigating that malware's original entry point ([GL.iNet, 2026-12-04](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 716e72be01b910eda0e6918fca176f61a562b56a: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -7 +7 @@ summary: >
  GL.iNet says an unauthorized party exploited a vulnerability in its GoodCloud remote-management service, identified on 2026-11-20, to install malicious software on some GL.iNet routers and KVM devices; its notice, updated on 2026-11-26, names a message-authorization error in GoodCloud's MQTT service that let a client send management messages to other users' devices, and a separate AstroWarp flaw that ran management input as root commands even with AstroWarp off. The cloud fix does not remove malware already installed; the per-model security firmware removes the known files, and for a device with known or suspected access GL.iNet now advises reinstalling without keeping settings, as RemoteToHome, which manages many of these routers, does. [-The-]{+On 2026-12-04 GL.iNet said the reverse-shell and other connections to a destination it lists between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation, so a session matching that destination, window and ports is on GL.iNet's word its own work, and RemoteToHome assesses that this use shows the cloud fix did not close the router flaw; the+} number of affected devices is [-not known, older malware dated from September 2025 is under investigation, and a compromised KVM may extend to the computer it controls.-]{+still unknown.+}
@@ -9 +9 @@ discovered_at: "2026-11-23T04:36:00Z"
updated_at: [-"2026-11-29T14:43:26Z"-]{+"2026-12-06T04:19:02Z"+}
@@ -33,0 +34,8 @@ sources:
  {+- url: "https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04"+}
{+    publisher: "GL.iNet (timeline and update, 2026-12-04)"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
{+  - url: "https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/"+}
{+    publisher: "BleepingComputer"+}
{+    date: "2026-12-05"+}
{+    role: corroborating+}
@@ -44,0 +53,3 @@ evidence:
  {+- quote: "We have confirmed that the activity matching these details was conducted as part of our investigation and remediation of this incident."+}
{+    publisher: "GL.iNet"+}
{+    source_url: "https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04"+}
@@ -47 +58 @@ sourcing_note: >
  GL.iNet is first-hand for the incident [-and, since its notice was-]{+and the two flaws (notice+} revised[-on-] 2026-11-23 and [-2026-11-26,-]{+2026-11-26) and+} for the [-two flaws;-]{+connections it says were its own on 2026-11-20 and 2026-11-21;+} BleepingComputer examined recovered scripts and RemoteToHome examined routers it manages, both independent of the [-vendor.-]{+vendor, and RemoteToHome's reading that the router flaw stayed open after the cloud fix is its own assessment.+} GL.iNet says keeping settings during the update may retain unauthorized changes, which matches RemoteToHome's finding that the firmware clean-up is partial.
@@ -68,0 +80,10 @@ updates:
  {+- at: "2026-12-06T04:19:02Z"+}
{+    run_id: 2026-12-06T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      GL.iNet said on 2026-12-04 that the reverse-shell and other connections to a destination it lists+}
{+      between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC were its own investigation and remediation, so+}
{+      a matching session is on its word not the attacker's. RemoteToHome assesses that this use shows the+}
{+      cloud fix did not close the router flaw, and GL.iNet's timeline lists security firmware for 10+}
{+      router models against a suspected infection path of the older malware.+}
{+    fields: [body, evidence, sources, sourcing_note, summary]+}
@@ -74 +95 @@ GL.iNet says it identified on 2026-11-20 a vulnerability in its cloud remote-man
[-BleepingComputer's analysis of-]{+BleepingComputer found that+} the installer script[-found that it-] replaces the netstat utility with a script that hides the attacker's server from connection listings ([BleepingComputer, 2026-11-22](https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/)). RemoteToHome Consulting reads the entry point as the router's GoodCloud client passing a value from a cloud message to the shell as root without checking[-it, a reading-] it[-says GL.iNet's own vulnerability report confirmed on 23 November; on GL-AXT1800 and GL-MT6000 units it opened a root reverse shell-] ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)). It also finds an older backdoor that may not be tied to the November attacks, and BleepingComputer reports files dated December 2025, so infection may predate 2026-11-20 ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026); [BleepingComputer, [-2026-11-22](https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/)); GL.iNet is investigating that older malware ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)).-]{+2026-11-22](https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/)).+}
@@ -80 +101,3 @@ GL.iNet lists security firmware per exact model (router minimums 4.3.31 to 4.11.
**Detection:** on the device, GL.iNet now points first to a community security check that examines files, startup entries, running processes and network connections ([GL.iNet, 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)). RemoteToHome[-never found the vendor's earlier single indicator, a process mimicking the cron daemon with an argument in /tmp, on any router it examined although other signs were present, and-] lists[-instead-] outbound `nc` sessions running an interactive shell {+(see Triage)+} and, surviving a restart, an empty state file in /etc dated 2026-11-20 or later on a router that does not use AstroWarp ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)).

{+**Triage:** a router-initiated shell session to the destination GL.iNet lists, inside its 2026-11-20 19:13 UTC to 2026-11-21 12:57 UTC window and on its listed ports, is on GL.iNet's word its own investigation and remediation, a confirmation it limits to activity matching those details ([GL.iNet, 2026-12-04](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04)).+}
@@ -86,0 +110,8 @@ GL.iNet revised its notice on 2026-11-23 and 2026-11-26 and now names the cause:

{+## Update — 2026-12-06T04:19:02Z+}

{+GL.iNet's timeline update of 2026-12-04 says that users reviewing device logs may see outbound investigation connections, reverse shells included, between 2026-11-20 19:13 UTC and 2026-11-21 12:57 UTC from devices to a destination and ports it lists, that the activity matching those details was conducted as part of its investigation and remediation of the incident, that one of the listed ports was used for device repair, and that the confirmation applies only to the activity identified by those details; it adds that these connections may have raised false alerts in monitoring tools and that it should have communicated this earlier ([GL.iNet, 2026-12-04](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04)). BleepingComputer reports that GL.iNet has not explained how it initiated the connections, what commands it executed, how many devices it accessed or whether owners authorised it ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/)).+}

{+BleepingComputer reports that RemoteToHome claims GL.iNet used the same AstroWarp/SD-WAN command injection the attackers used ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/)). RemoteToHome's page, last reviewed on 2026-12-05, assesses that this use shows the cloud fix did not close the router flaw: GL.iNet dates the cloud-side fix to 05:44 UTC on 20 November and its own commands ran as root through the router flaw from 19:13 UTC that evening, and on a router without the security firmware a command placed in the address field of a GoodCloud virtual_ip_info message still runs as root when it arrives through GoodCloud ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)). RemoteToHome also says the shells were unencrypted and open to anyone able to redirect the connection, as shown in its lab on 3 December, and kept redialling for days on routers that were not restarted ([RemoteToHome, 2026-11-23](https://github.com/RemoteToHome-io/gl-security-incident-2026)), and that it has found no evidence that third parties intercepted or hijacked them ([BleepingComputer, 2026-12-05](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/)).+}

{+GL.iNet's timeline also lists a security firmware release for 10 router models that addresses a suspected infection path associated with the older malware, and says it is still investigating that malware's original entry point ([GL.iNet, 2026-12-04](https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04)).+}
