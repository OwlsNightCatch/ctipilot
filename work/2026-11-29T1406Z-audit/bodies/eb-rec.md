---
title: "CVE-2026-133342: Events Booking"
author: Phil E Taylor
url: https://mysites.guru/vulnerabilities/CVE-2026-133342/
hostname: mysites.guru
description: Unauthenticated SQL Injection, Actively Exploited in Events Booking, rated High. Fixed in 4.9.7. mySites.guru checks every site you manage.
sitename: mySites.guru
date: "2026-11-26"
tags: ['CVE-2026-133342', 'Events Booking', 'Joomla', 'vulnerability', 'High']
fingerprint: d2fcec43097db699
language: en
image: https://mysites.guru/img/og-image.webp?v=20261116
pagetype: website
filedate: "2026-11-29"
---
Affected versions: \< 4.9.7

Full advisory: [our disclosure post](https://mysites.guru/blog/events-booking-5-12-0-sql-injection/)

NewIntroducing Preflight: see what a Joomla extension or WordPress plugin zip contains before you install it, with nothing installed or run[See how it works](https://mysites.guru/blog/introducing-mysites-guru-preflight/)

CVE-2026-133342HighCVSS 8.7CVE published 26 November 2026Added to mySites.guru 26 November 2026

Joomla 3 branch of Events Booking. CVE-2026-133342 (Joomla CNA, CVSS 4.0 8.7 High, exploitation: attacked) is an unauthenticated SQL injection in the public event registration form: the submitted event id was not cast to an integer before being added to a database query, so an anonymous visitor could read the database (user accounts, password hashes, registrant records) without logging in. It was exploited on a live site before any fix existed. The CVE record lists versions 1.0.0 to 5.11.0 as affected, which includes the Joomla 3 (4.x) line. JoomDonation released 4.9.7 for Joomla 3.9 and 3.10 on 26 November 2026, through Joomla's updater, linked to the 5.12.0 security release notice. mySites.guru has not checked the 4.9.x code. Update to 4.9.7 or later. Sites on the Joomla 4/5/6 line are covered by a separate rule and must go to 5.12.0. Reported by Tim Davis and Phil Taylor of mySites.guru.

CVE-2026-133342 is checked by 2 rules. Find the extension and release line your site runs:

| Extension | Affected versions | Fixed in | What to do | 
|---|---|---|---|
| [Events Booking](https://mysites.guru/vulnerabilities/eventbooking/) | before 4.9.7 | 4.9.7 | Update Events Booking to 4.9.7 or later. | 
| [Events Booking](https://mysites.guru/vulnerabilities/eventbooking/) | from 5.0.0 up to but not including 5.12.0 | 5.12.0 | Update Events Booking to 5.12.0 or later. | 

The base metrics as Joomla CNA published them, and what each one means for a site running an affected version. Threat and environmental metrics are left out: they describe a moment or a particular install rather than the flaw.

8.7 High

CVSS 4.0, scored by Joomla CNA`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N/E:A`
- AV:N Attack vector
  Network. Reachable across the internet
- AC:L Attack complexity
  Low. Nothing to work around, it just works
- AT:N Attack requirements
  None. Works against any affected install
- PR:N Privileges required
  None. No account needed
- UI:N User interaction
  None. Nobody has to be tricked into anything

- VC:H Confidentiality
  High. Everything the site holds can be read
- VI:N Integrity
  None. Nothing can be altered
- VA:N Availability
  None. The site stays up

- SC:N Confidentiality
  None. Other systems keep their data
- SI:N Integrity
  None. Other systems keep their integrity
- SA:N Availability
  None. Other systems stay up

1. 26 November 2026CVE-2026-133342 record published by its CNA
2. 26 November 2026mySites.guru check added for Events Booking (before 4.9.7)
3. 26 November 2026mySites.guru check added for Events Booking (from 5.0.0 up to but not including 5.12.0)
4. 26 November 2026[We published: Events Booking for Joomla: SQL Injection CVE-2026-133342 Exploited Before the Fix](https://mysites.guru/blog/events-booking-5-12-0-sql-injection/)

[Events Booking](https://mysites.guru/vulnerabilities/eventbooking/) - Events Booking (com\_eventbooking) 5.x below 5.12.0 - Unauthenticated SQL Injection, Actively Exploited

CVE-2026-133342 (Joomla CNA, CVSS 4.0 8.7 High, exploitation: attacked). Events Booking for Joomla had an unauthenticated SQL injection in the public event registration form: the submitted event id was not cast to an integer before being added to a database query for the registration's custom fields. An anonymous visitor could read the database (user accounts, password hashes, registrant records) without logging in and without buying a ticket. It was exploited on a live site before any fix existed. The CVE record lists versions 1.0.0 to 5.11.0 as affected; mySites.guru confirmed the vulnerable code in 5.8.1, 5.9.0, 5.10.0 and 5.11.0. JoomDonation released 5.12.0 as a security release on 26 November 2026. Update to 5.12.0 or later. Joomla 3 sites on the 4.x line are covered by a separate rule and must go to 4.9.7. Reported by Tim Davis and Phil Taylor of mySites.guru.

Affected versions: ≥ 5.0.0 and \< 5.12.0

Updating for CVE-2026-133342 alone can leave a site on a release another rule still matches. These are the other flaws we check for in the same extension.

Latest safe version: 5.12.0

- [CVE-2026-58149](https://mysites.guru/vulnerabilities/CVE-2026-58149/) Critical, from 5.0.0 up to but not including 5.8.1
- [CVE-2026-60024](https://mysites.guru/vulnerabilities/CVE-2026-60024/) Critical, from 5.0.0 up to but not including 5.8.1
- [CVE-2026-60025](https://mysites.guru/vulnerabilities/CVE-2026-60025/) Critical, from 5.0.0 up to but not including 5.8.1
- [CVE-2026-63047](https://mysites.guru/vulnerabilities/CVE-2026-63047/) Medium, from 5.0.0 up to but not including 5.8.2

- [CVE-2026-133342 on cve.org (the official CVE record)](https://www.cve.org/CVERecord?id=CVE-2026-133342)
- [CVE-2026-133342 in the NIST National Vulnerability Database](https://nvd.nist.gov/vuln/detail/CVE-2026-133342)
- [Events Booking for Joomla: SQL Injection CVE-2026-133342 Exploited Before the Fix](https://mysites.guru/blog/events-booking-5-12-0-sql-injection/)

It depends on the extension and release line your site runs. For Events Booking before 4.9.7: update Events Booking to 4.9.7 or later. For Events Booking from 5.0.0 up to but not including 5.12.0: update Events Booking to 5.12.0 or later.

Joomla CNA scores it 8.7 (High) under CVSS 4.0. In plain terms: reachable across the internet, no account needed and nobody has to be tricked into anything.

A free audit tells you which of your Joomla and WordPress sites run an affected version, which are out of date, and which have not been backed up. No card required. If a site is already compromised, [fix.mysites.guru](https://fix.mysites.guru/) is a single fixed fee per incident, usually resolved the same day.

This check is part of the [mySites.guru Joomla vulnerability scanner](https://mysites.guru/joomla-vulnerability-scanner/), which reads every installed extension's version on each audit. Browse the rest of the [Joomla vulnerability database](https://mysites.guru/vulnerabilities/).

Rules current as of 29 November 2026.
