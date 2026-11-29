---
title: "Security Notice: GoodCloud Remote Management Incident"
author: GL iNet
url: https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20
hostname: gl-inet.com
description: On November 20, 2026, GL.iNet identified a vulnerability in its cloud remote management services. An unauthorized party exploited the vulnerability to access and install malicious software on some GL.iNet routers and KVM devices.
sitename: GL.iNet
date: "2026-11-20"
fingerprint: ae33fe154c1722ec
language: en
image: https://www.gl-inet.com/cdn/shop/articles/20261121-145609_1200x675.jpg?v=1795244669
pagetype: article
filedate: "2026-11-29"
---
# Security Notice: GoodCloud Remote Management Incident


**Unauthorized access to some GoodCloud-connected GL.iNet routers and**

**KVM**

**devices**

## What happened and how we responded

[technical details](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20#technical-details-and-investigation-findings).

## Who is affected

**Receiving this notice, seeing an update prompt, or finding your model in the download tables does not mean your device was accessed.**This incident involved devices connected to GoodCloud; a connection alone does not establish that an attack occurred.

| Your situation | What it means and what to do | 
|---|---|
| **Your device never connected to GoodCloud** | It was not exposed through this incident's attack path. Update the firmware as                   routine security maintenance. This incident alone is not a reason to reset the device or                   replace passwords and keys. | 
| **Your device connected to GoodCloud, but you have no evidence of unauthorized                     access** | It may have been exposed, but compromise is not confirmed. Install the security firmware and                   follow the precautionary password and key guidance below. | 
| **GL.iNet identified your device as affected, or you have evidence or a reasonable                     suspicion of unauthorized access** | Follow the recovery guidance below. If access appears to be ongoing, contain it first. For                   an affected KVM, also check the connected computer as a precaution. | 

## November 26 update: Older malware reports

[RemoteToHome reports files dated as early as September 2025](https://github.com/RemoteToHome-io/gl-security-incident-2026#what-has-been-found-beyond-that).

[Newer firmware builds it reviewed include cleanup for the known files](https://github.com/RemoteToHome-io/gl-security-incident-2026#fixed-firmware). We are still checking how it reached devices and whether it is connected to the November 20 incident.

**This does not mean your router is affected.**Follow the update steps below, or contact

[Support](mailto:support@gl-inet.com)if you need help checking your device.

## What you should do now

### For all users: install the security firmware

**exact model**, using the official links below. You can update through the device's administration page; you do not need to run terminal commands or a security check first. Follow the

[router upgrade guide](https://docs.gl-inet.com/router/en/4/tutorials/how_to_upgrade_downgrade_router/)or

[KVM upgrade guide](https://docs.gl-inet.com/kvm/en/faq/firmware_upgrade/).

**An update prompt alone does not require a reset or password changes.**If you want an optional check or need to preserve evidence, do that before restarting, resetting, or updating, since those actions can remove signs of earlier activity.

### If unauthorized access is known or suspected: contain and recover

**For the strongest standard recovery assurance, download the official security firmware, install it without keeping settings, and manually configure the device again.**Use new passwords and keys, and do not restore a backup from a potentially compromised device. On routers, turn

**Keep Settings**off; on KVMs that offer it, clear

**Save current configuration**. The upgrade guides above explain these options. If your model's options differ, ask Support for the appropriate procedure. A factory reset alone does not install the security fixes.

**Keeping settings remains an option you may choose**, including to preserve remote access. The update still provides targeted cleanup for the known November 20 malware and can substantially reduce the risk from that malware. However, it may retain other unauthorized changes, so it provides less recovery assurance than reinstalling without settings. Contact Support if you need help choosing an approach or suspicious activity continues.

[KVM guidance in the incident announcement](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056/1).

### If your device connected to GoodCloud: replace potentially exposed passwords and keys

**stored on or accessible from the GL.iNet device**as a precaution, even if a check finds nothing. Examples include its administrator password and, if used, VPN and SSH keys. This advice does not mean every connected device was accessed or every password was copied. An update cannot revoke a key or password that was already copied.

**Simply connecting a computer by Ethernet or Wi-Fi does not, by itself, establish that its passwords were exposed.**If you are unsure which credentials need changing, ask Support. The

[technical discussion of credential exposure](https://forum.gl-inet.com/t/quickly-check-if-your-router-is-under-attack/73070/34)explains why these precautions matter after unauthorized administrator access.

## Download and install the security update

**disables the known malware from this incident and removes its related files and the traces identified during our investigation**, including when settings are retained. It provides targeted cleanup; it is not a general malware scan or a complete integrity check. Additional vulnerability fixes and their cloud or firmware coverage are explained in

**Technical details and investigation findings**.

**These tables list models with published security firmware, not confirmed compromised models.**Install the latest stable release for your exact model; the versions below are the minimum security versions listed in this notice. If you installed a security beta, move to the latest stable release.

### Router security firmware downloads

| Model | Minimum security version | 
|---|---|
|  | 4.11.2 | 
|  | 4.10.4 | 
|  | 4.10.3 | 
|  | 4.9.4 | 
|  | 4.9.2 | 
|  | 4.8.8 | 
|  | 4.8.5 | 
|  | 4.7.15 | 
|  | 4.5.24 | 
|  | 4.3.31 | 

### KVM security firmware downloads

[GL.iNet Download Center](https://dl.gl-inet.com/)or ask

[Support](mailto:support@gl-inet.com)which update applies. Do not install another model's firmware. The table is an update list, not a determination of which individual devices were affected.

## Optional device checks before updating

**Updating is the primary action.**A check is optional and is not a prerequisite for installing the security firmware. If you want to check first, do so before restarting, resetting, or updating. Neither method below can rule out previous access or certify that a device is free of compromise.

### First choice for broader coverage: community security check

[community security check](https://gl-i.net/security/csa-2026-01/fix/)examines files, startup entries, running processes, and network connections for a broader set of known indicators. It can also flag indicators of the separate router persistence finding described below.

[source code](https://github.com/admonstrator/glinet-csa-2026-01), and use

**check-only**mode. Administrator access is required. Skip evidence collection, cleanup, and report submission if you only want to check. An unfamiliar change flagged for review is not automatically proof of infection. You may ask Support for help instead of running a script.

### Optional KVM check — limited coverage

[KVM quick-check instructions on the GL.iNet forum](https://forum.gl-inet.com/t/quickly-check-if-your-kvm-is-under-attack/73069/1). A negative result does not rule out compromise; follow this bulletin's firmware and recovery guidance.

## Technical details and investigation findings

### How the incident happened

**GL.iNet's GoodCloud deployment**, not a claim that every EMQX installation is vulnerable. The

[GoodCloud report](https://github.com/gl-inet/CVE-issues/blob/main/GoodCloud/EMQX%20Authorization%20Bypass%20Leading%20to%20Remote%20Code%20Execution.md)describes the service-side authorization problem.

[AstroWarp/SD-WAN input-handling flaw](<https://github.com/gl-inet/CVE-issues/blob/main/4.0.0/AstroWarp(SDWAN)%20API%20Command%20Injection%20via%20thevirtual_ip_info%20Field%20Allows%20Arbitrary%20Command%20Execution%20as%20Root.md>)could cause management input to be executed as commands with root (administrator) privileges on affected routers, even when AstroWarp was turned off. A

[community report](https://forum.gl-inet.com/t/quickly-check-if-your-router-is-under-attack/73070/34)documents unauthorized remote command access on a GoodCloud-connected router. The RTTY finding below concerns remote-terminal connection security. These are distinct issues; the router command-injection flaw should not be assumed to explain every KVM compromise.

### Vulnerability reports and remediation coverage

**Official CVE identifiers remain subject to assignment/publication confirmation**; report titles and internal tracking references are not CVE numbers.

| Vulnerability report | Security impact | Remediation and firmware coverage | 
|---|---|---|
| **GoodCloud message authorization** — [GitHub                     report](https://github.com/gl-inet/CVE-issues/blob/main/GoodCloud/EMQX%20Authorization%20Bypass%20Leading%20to%20Remote%20Code%20Execution.md) | Unauthorized messages could change device configuration or invoke device management APIs.                   Further impact depends on what the device accepts and processes. | The report identifies GoodCloud v3.19.13 as affected and v3.19.14 as fixed. The identified                   cloud attack path was blocked on November 20. This is a service-side fix; device firmware                   separately provides incident malware cleanup. | 
| **AstroWarp/SD-WAN command injection** — [GitHub                     report](<https://github.com/gl-inet/CVE-issues/blob/main/4.0.0/AstroWarp(SDWAN)%20API%20Command%20Injection%20via%20thevirtual_ip_info%20Field%20Allows%20Arbitrary%20Command%20Execution%20as%20Root.md>) | Insufficient input validation could allow root command execution on the listed routers,                   including with AstroWarp disabled. | The report lists model-specific **expected fix** versions. The download tables                   above identify published incident security releases; check the exact model and build. The                   report's planned-version wording alone does not verify every shipped build. This router                   finding is not a KVM vulnerability claim. | 
| **RTTY configuration and TLS certificate verification** — [GitHub                     report](https://github.com/gl-inet/CVE-issues/blob/main/common/Root%20Access%20via%20Rtty%20Configuration%20Modification%20and%20TLS%20Certificate%20Verification%20Bypass.md) | If relevant startup arguments can be modified, intended server-certificate verification can                   be bypassed, allowing connection to an attacker-controlled terminal server and root access. | The report identifies **1.10.3** as fixed for RM1, RM10, RM10RC, RM1PE, RM1V2,                   and RM4PE, and **1.8.7** for RMQ1. Its router entries use **expected                     fix** wording; those entries do not by themselves confirm publication or verification                   of every planned router fix. | 

**Fixing a vulnerability and cleaning up a compromised device are different tasks.**The versions above describe the linked reports' remediation status; they are not a finding that every listed device was attacked. Retained settings, copied credentials, and changes outside the targeted cleanup can still require recovery action.

### Technical background on the older malware

`urandom_seed` startup script. See
        [RemoteToHome's analysis](https://github.com/RemoteToHome-io/gl-security-incident-2026/blob/main/docs/older-backdoor-loader.md)and

[firmware cleanup review](https://github.com/RemoteToHome-io/gl-security-incident-2026#fixed-firmware). Reported file dates do not establish the initial infection date or entry point. The review covers known files in the builds examined, rather than a guarantee that every possible unauthorized change is removed.

### Recovery guidance for advanced users

- **Keeping settings can also keep unwanted changes.** [Community
              KVM testing](https://github.com/RemoteToHome-io/gl-security-incident-2026/blob/main/docs/kvm-firmware.md) reported that an added startup script and SSH key survived a
            configuration-preserving upgrade on a test RM1. This illustrates a recovery limit; it does not
            establish that every affected KVM had those modifications. For known or suspected compromise,
            reinstall without keeping configuration using the model's supported upgrade options.
- **If problems continue after reinstalling.** [Community
              recovery analysis](https://github.com/RemoteToHome-io/gl-security-incident-2026#if-you-find-something) explains that a normal reset or firmware reinstall may not rewrite every
            flash region. This does not mean those areas were changed during the attack. If suspicious
            activity continues after recovery, contact Support for advice for your model.
- **Other devices and credentials.** We have not confirmed access to other devices
            through a compromised GL.iNet device. However, root access can expose credentials held on that
            device, as explained in the [remote-access
              case report](https://forum.gl-inet.com/t/quickly-check-if-your-router-is-under-attack/73070/34). Not confirming access to another device does not eliminate that credential risk.

### Investigation and further updates

## Our commitment to customers

## Frequently asked questions

### 1. Was my device affected by this incident?

### 2. Does a check that finds nothing mean my device was unaffected?

### 3. Who needs to change passwords and keys or check other devices?

**What you should do now**.

### 4. Can the same GoodCloud attack path still be used?

### 5. Will I receive an email if my device was affected?

**Not receiving an email is not proof that a device was unaffected.**Do not wait for a notification before installing the security firmware or seeking help if you suspect compromise.

### 6. Do I need to factory reset or reinstall firmware?

**Keep Settings**on a router or

**Save current configuration**on a supported KVM upgrade. Keeping settings remains your choice, with the cleanup limits explained above. A reset alone does not install the fixes. See the linked upgrade guides or ask Support about your model.

## Contact

[support@gl-inet.com](mailto:support@gl-inet.com). To report a security issue, email

[security@gl-inet.com](mailto:security@gl-inet.com).

## Update history

- **November 20, 2026 (UTC):** Initial notice issued.
- **November 22, 2026 (UTC):** Added the community security check and further
            information.
- **November 23, 2026 (UTC):** Updated with pending CVE reports and additional findings.
- **November 26, 2026 (UTC):** Added an older malware finding and updated cleanup guidance.

##### About GL.iNet

Founded in 2010, GL.iNet is a leading provider of innovative routers and networking solutions. From compact travel routers to cutting-edge remote KVMs, GL.iNet delivers award-winning networking technology designed for performance and security.

GL.iNet gives people and organizations the power to connect with confidence. By putting control in the hands of users, GL.iNet supports the productivity and collaboration that shape a Good Life.
