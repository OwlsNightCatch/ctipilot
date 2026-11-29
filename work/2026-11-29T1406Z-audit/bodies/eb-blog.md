---
title: "Events Booking SQL Injection: 5.12.0, 4.9.7"
author: Phil E Taylor
url: https://mysites.guru/blog/events-booking-5-12-0-sql-injection/
hostname: mysites.guru
description: "Events Booking SQL injection CVE-2026-133342: update the Joomla extension to 5.12.0, or 4.9.7 on Joomla 3. It needs no login and was exploited before a fix."
sitename: mySites.guru
date: "2026-11-26"
categories: ['Manage Multiple Joomla Sites']
tags: ['security', 'joomla', 'events booking', 'com_eventbooking', 'sql injection', 'vulnerability', 'actively exploited', 'joomla extension security issues']
fingerprint: f3fec80718bdf6d1
language: en
image: https://mysites.guru/img/og/blog/events-booking-5-12-0-sql-injection.png?v=20261116
pagetype: article
filedate: "2026-11-29"
---
# Events Booking for Joomla: SQL Injection CVE-2026-133342 Exploited Before the Fix

JoomDonation released [Events Booking 5.12.0](https://joomdonation.com/forum/events-booking-change-log/83172-26-november-2026-events-booking-version-5-12-0-security-released.html) on 26 November 2026 under the heading “Events Booking version 5.12.0 Security Released”. The whole note reads: “Please update ASAP. Details will be published later”. [Events Booking](https://joomdonation.com/joomla-extensions/events-booking-joomla-events-registration.html) is a Joomla extension (com\_eventbooking). Later the same day JoomDonation released 4.9.7 for Joomla 3, and the Joomla CNA published [CVE-2026-133342](https://mysites.guru/vulnerabilities/CVE-2026-133342/) for the flaw.

It is an Events Booking SQL injection in the public registration form that needs no login, and it was used against a live site before any fix existed. Tim Davis of Cybersalt spotted it, and mySites.guru traced it and reported it to the vendor two days before the release.

Update Events Booking to 5.12.0 now

Update every Joomla site running Events Booking 5.x to 5.12.0 today, including sites you updated in July for the earlier fixes, and every Joomla 3 site running 4.x to 4.9.7. Updating Joomla core does not help, because the flaw is in the extension. If the update has to wait, there are [two interim steps](https://mysites.guru/blog/events-booking-5-12-0-sql-injection/#if-you-cannot-update-today).

[CVE-2026-133342](https://mysites.guru/vulnerabilities/CVE-2026-133342/)Events Booking: unauthenticated SQL injection in the registration form

HighJoomla CNA, CVE record

No login is needed. On a site with a published event that accepts guest registrations, an attacker can read the site's database, including Joomla user accounts, password hashes and registrant records. The effect is read access.

`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N/E:A`
## What does this mean?

CVSS 4.0 scores how severe a flaw is, from 0 (no impact) to 10 (critical). Each pair of letters in the string above is one metric; here is what this one's says.

How it is reached

- AV:N
  Network: Reachable across the internet
- AC:L
  Low: Nothing to work around, it just works
- AT:N
  None: Works against any affected install
- PR:N
  None: No account needed
- UI:N
  None: Nobody has to be tricked into anything

What it does to the site

- VC:H
  High: Everything the site holds can be read
- VI:N
  None: Nothing can be altered
- VA:N
  None: The site stays up

What it does beyond the site

- SC:N
  None: Other systems keep their data
- SI:N
  None: Other systems keep their integrity
- SA:N
  None: Other systems stay up

## TL;DR

- Events Booking 5.12.0, released 26 November 2026, is JoomDonation’s security release. Install it today
- Joomla 3 sites get 4.9.7, released the same day through Joomla’s updater. We have not checked the 4.9.x code
- The flaw is [CVE-2026-133342](https://mysites.guru/vulnerabilities/CVE-2026-133342/), CVSS 4.0 8.7 High, with exploitation marked as attacked. The record lists every version up to 5.11.0 as affected
- The flaw is an SQL injection in the public event registration form of a Joomla extension. It needs no login and no paid ticket
- It is blind: nothing shows on the page, but an attacker can read the database over repeated requests, including Joomla user accounts, password hashes and registrant records
- It was exploited on a live site on 24 November 2026, two days before a fix existed
- We checked 5.8.1, 5.9.0, 5.10.0 and 5.11.0 and all four have the same vulnerable code. Sites updated for the July 2026 fixes are still affected
- On 26 November 2026, 58.5% of Events Booking installs on Joomla sites connected to mySites.guru were on those versions

## How the Events Booking flaw was found

Tim Davis of Cybersalt found it while maintaining a client site. A scanner hit that site on the morning of 24 November 2026, and the server logs were consistent with the injection running: hundreds of PHP warnings from one line of the extension, and hundreds of slow database queries.

He reported it privately to Phil Taylor at mySites.guru the same day and asked for it to be verified. We confirmed the path from the registration form to the database query and, on 24 November 2026 reported it to the Joomla Security Strike Team (JSST) and to JoomDonation, crediting Tim Davis. On 26 November the JSST asked JoomDonation for news of a fix, given that the flaw was being exploited, and JoomDonation replied that it was preparing a release and that a Joomla 3 update would also be provided.

JoomDonation posted version 5.12.0 in its forum changelog on 26 November 2026. Later that day its update server began offering 4.9.7 to Joomla 3.9 and 3.10 sites, with the 5.12.0 security notice as its release information.

## What can an attacker do with it?

An attacker can read the site’s database without logging in. The injection is blind, which means the query results do not appear on the page. The attacker instead asks the database a long series of yes-or-no questions and measures how long each response takes, recovering the data a piece at a time over repeated requests.

That data includes the Joomla user accounts and their password hashes, and the registrant records Events Booking holds: the names, emails and addresses of the people who signed up for events. The effect is reading data: our vector rates confidentiality high and leaves integrity and availability unaffected.

The attack needs a site where all of these are true, and they are common:

- The site has a published event that accepts registrations from guests
- The site’s custom registration fields are configured in one of the common ways
- The registration form has no CAPTCHA

The Joomla form token is no barrier, because the form gives a valid one to every guest who opens it. No paid ticket is needed either, since the flaw is reached on the free registration path as well as the paid one. Before the CVE existed we scored those conditions as an attack requirement (AT:P), for 8.2. The Joomla CNA treated them as no requirement at all and scored it 8.7, marking exploitation as attacked, and that is the score we use. Either way it is High, and the urgency comes from the flaw being exploited before a fix existed.

## Why the bad value gets through

Events Booking does check the value. One value from the registration form is tested as a whole number, and that test works. The problem is which copy the code uses afterwards: the checked number serves one purpose, while the original text, as submitted, is the copy stored on the registration and later placed, unquoted, into a database query.

A second detail keeps the request alive long enough to matter. The extension switches off MySQL strict mode for its own queries, so saving the registration with a malformed value succeeds with no error instead of failing. The unchecked text stays in memory and reaches the query.

If you write PHP for Joomla, this is a pattern worth recognising in your own code. Validation that produces a clean copy protects only the code that goes on to use that copy. Anything that reads the original afterwards has had no validation at all, however careful the check looked in review. Turning off strict mode makes it worse, because it removes the database error that would otherwise have stopped the request.

None of this code belongs to Joomla. Updating Joomla core leaves the extension exactly as it was, so a site can be on the newest Joomla release and still be exposed.

## Which Events Booking versions are affected?

The CVE record lists Events Booking 1.0.0 to 5.11.0 as affected. We checked the code in 5.8.1, 5.9.0, 5.10.0 and 5.11.0, and the same vulnerable code is in all four. Version 5.11.0, released on 21 October 2026, was the newest before the security release. We did not check versions before 5.8.1 ourselves.

We have not checked the Joomla 3 line (4.9.x) either. JoomDonation told the JSST on 26 November that a Joomla 3 update would follow, and the same day it released 4.9.7 for Joomla 3.9 and 3.10 and pointed it at the 5.12.0 security notice. It has not said what 4.9.7 changes. The CVE’s range covers the whole 4.x line, so treat every Joomla 3 install below 4.9.7 as affected and update it.

Sites updated in July 2026 are still affected. Events Booking had two earlier security fixes then, both for different issues: an [anonymous file upload and user enumeration](https://mysites.guru/blog/events-booking-unauthenticated-upload-user-enumeration/) fixed in 5.8.1, and an invoice IDOR fixed in 5.8.2. A site that updated to 5.8.1 or 5.8.2 for those is still affected by this one.

[Events Booking for Joomla exposes personal and financial data from invoicesRead the full post](https://mysites.guru/blog/events-booking-invoice-idor/)

## How many Events Booking sites are still exposed?

On the day of the release, 58.5% of installs were on a version we checked and found vulnerable. We measured Events Booking installs on the Joomla sites connected to mySites.guru on 26 November 2026:

Share of Events Booking installs on Joomla sites connected to mySites.guru and seen in the last 30 days, measured 26 November 2026.

## How mySites.guru flags it

mySites.guru flags every connected Joomla site running Events Booking 5.0.0 to below 5.12.0, and every Joomla 3 site below 4.9.7, through the vulnerable extension check in the [Joomla vulnerability scanner](https://mysites.guru/joomla-vulnerability-scanner/). We first flagged 5.8.1 and later, the versions we had checked, and widened it to the CVE’s range once the record was published. All of the rules are listed on our [Events Booking vulnerability page](https://mysites.guru/vulnerabilities/eventbooking/).

If you look after many Joomla sites, the [bulk update](https://mysites.guru/bulk-update-joomla/) page is the place to push the extension update across all of them.

## If you cannot update today

Two interim steps reduce the exposure until 5.12.0, or 4.9.7 on Joomla 3, is installed:

1. Add a CAPTCHA to the Events Booking registration form. The attack depends on the form having none.
2. Close guest registration, or unpublish the events that are open for registration, until the site is updated. The attack depends on a published event that accepts registrations from guests.

Neither step replaces the update. They narrow the conditions the attack needs, and the vulnerable code is still on the site until Events Booking 5.12.0 (or 4.9.7 on Joomla 3) is installed.

## If your site may already have been hit

The flaw was in use before the fix existed, so a site that met the three conditions should be checked as well as updated.

Look in the server and PHP error logs for a burst of warnings from Events Booking at times when registrations were being submitted, and in the database’s slow query log for a run of slow queries in the same period. That pairing is what the affected site’s logs showed. A clean log helps, but logs rotate and some servers keep none.

If you find it, or cannot rule it out, treat the database as read. Reset the passwords of the site’s administrator accounts and review the Super User list for accounts you do not recognise. Registrant personal data may have been read too, which can be a GDPR matter for the organisation running the events. Update to 5.12.0, or 4.9.7 on Joomla 3, either way.

## Timeline

1. Events Booking 5.11.0 released By JoomDonation. The newest version before the security release, and one of the four we checked.
2. Exploitation seen on a live site Tim Davis of Cybersalt sees it in a client site's server logs and reports it privately to mySites.guru.
3. mySites.guru verifies and reports it To the Joomla Security Strike Team and JoomDonation, crediting Tim Davis.
4. Events Booking 5.12.0 released By JoomDonation, as a security release.
5. [CVE-2026-133342](https://mysites.guru/vulnerabilities/CVE-2026-133342/) published
By the Joomla CNA: CVSS 4.0 8.7 High, versions 1.0.0 to 5.11.0 affected, crediting Tim Davis and Phil Taylor.
6. mySites.guru flags affected sites Every connected Joomla site running Events Booking 5.8.1 to below 5.12.0.
7. Events Booking 4.9.7 released for Joomla 3 By JoomDonation, through Joomla's updater, linked to the 5.12.0 security release notice.
8. mySites.guru flags Joomla 3 sites Every connected Joomla 3 site running Events Booking below 4.9.7, and 5.x from 5.0.0 rather than 5.8.1, following the CVE's range.

## Further Reading

- [Events Booking 5.12.0 security release note](https://joomdonation.com/forum/events-booking-change-log/83172-26-november-2026-events-booking-version-5-12-0-security-released.html) - JoomDonation's forum changelog entry for the release.
- [CVE-2026-133342](https://www.cve.org/CVERecord?id=CVE-2026-133342) - the Joomla CNA's record.
- [JoomDonation's Events Booking update feed](https://updates.joomdonation.com/eventsbooking.xml) - the update server that offers 5.12.0 to Joomla 4 to 6 and 4.9.7 to Joomla 3.9 and 3.10.
- [Events Booking product page](https://joomdonation.com/joomla-extensions/events-booking-joomla-events-registration.html) - the vendor's page for the extension.
- [Events Booking on our vulnerability list](https://mysites.guru/vulnerabilities/eventbooking/) - the rules mySites.guru uses to flag affected sites.
- [Events Booking 5.8.1: anonymous file upload and user enumeration](https://mysites.guru/blog/events-booking-unauthenticated-upload-user-enumeration/) - the first of the July 2026 fixes, a different issue.
- [Events Booking 5.8.2: invoice IDOR](https://mysites.guru/blog/events-booking-invoice-idor/) - the second July 2026 fix, also a different issue.

## Frequently Asked Questions

## Which Events Booking version should I install?

[CVE-2026-133342](https://mysites.guru/vulnerabilities/CVE-2026-133342/), whose record lists every version up to 5.11.0 as affected. Joomla 3 sites on the 4.x line should install 4.9.7, released the same day.

## Is there a CVE for the Events Booking SQL injection?

[CVE-2026-133342](https://mysites.guru/vulnerabilities/CVE-2026-133342/), published by the Joomla CNA on 26 November 2026, scored CVSS 4.0 8.7 High with exploitation marked as attacked. The record lists Events Booking 1.0.0 to 5.11.0 as affected and 5.12.0 as the fix.

## Does an attacker need a login to exploit the Events Booking SQL injection?

## I updated Events Booking in July for the earlier fixes. Am I safe?

## What about Joomla 3 sites running Events Booking 4.9.x?

## Who found the Events Booking SQL injection?

[Written and edited by a human, with AI assistance. Our approach to AI](https://mysites.guru/ai-statement/)
