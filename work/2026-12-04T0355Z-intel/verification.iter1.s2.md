**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:36:00Z · ended_at=2026-12-04T04:40:21Z · duration_seconds=261

## Verification report: 2026-12-04T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim 43c4e6aa15 · "Azure APIM Classic CVE-2026-139934 exploited, secrets exposed; Microsoft and NSM: rotate every token and secret"
  Microsoft's record conditions rotation on exposure: 'review the Azure Service Health notification ... for exposure criteria ... For exposed instances, rotate credentials and secrets stored in APIM'. Only NSM tells every APIM user 'må rullere alle tokens og secrets'. The headline gives the unconditional 'every' to Microsoft too. Reword, e.g. 'NSM: rotate every token and secret; Microsoft: rotate on exposed instances', cited to https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934 and the NSM page.
  class: modality

#2 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim e8fe738be5 · "tells Classic-tier customers to rotate APIM secrets and the Key Vault secrets it references"
  MSRC page: 'Customers using Azure API Management Classic Developer, Basic, Standard, or Premium should review the Azure Service Health notification ... for exposure criteria and immediate recommended actions. For exposed instances, rotate credentials and secrets stored in APIM, and rotate secrets stored in Azure Key Vault that are referenced by APIM.' The summary drops the 'exposed instances' bound (the body's Update section keeps it: 'tells exposed customers to rotate'). Say Microsoft tells customers with exposed instances to rotate.
  class: modality

#3 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim daa682fd50 · "so customers must rotate APIM secrets and the Key Vault secrets it references"
  The update record's summary states an unconditional 'must rotate' for customers; the MSRC page says 'For exposed instances, rotate credentials and secrets stored in APIM' and sends customers to the notification for exposure criteria, and the Update section itself says 'tells exposed customers'. The summary says more than the section (check 10d). Add the exposed-instance bound.
  class: modality

#6 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · claim 7ec1c854bd · "Acronis Backup plugin for cPanel & WHM and Plesk is exploited and on CISA KEV; update to 1.9.3.1031 or 1.8.12-659"
  (low confidence) Acronis: 'Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments.' It does not say the Plesk extension is exploited, and the entry's own body says the advisory does not say 'whether the Plesk extension is exploited'. The headline (and the title's 'improper authorization exploited') reads as covering both products. Name the exploited product ('the cPanel & WHM plugin is exploited') or say the Plesk extension is affected.
  class: exploitation

### F9 Surface contradiction

#5 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · "**Exposure:** NSM's guide reads the RuntimeVersion ... lower numbers are still vulnerable ... an organisation whose instance is not updated is asked to contact the vendor"
  (low confidence) The update added cves[].fixed 'platform remediated by Microsoft on 2026-11-19, no update to install' from the MSRC page ('Why is there no downloadable security update? Microsoft remediated the platform issue on November 19, 2026'), while the Exposure line (NSM, https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management: 'Lavere nummere, forsatt sårbar') still tells readers to check the RuntimeVersion patch threshold, and the Defender takeaway still opens 'patching is not the end'. The entry never reconciles customer-side patch state with a platform-side fix. Add a sentence saying how the two readings fit (or that Microsoft's page does not mention the runtime check).

### F11 Editorial / less-is-more flags

#7 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · "plugin 1.9.4 has no fixed build yet"
  A status that can change (Acronis: 'If you are on version 1.9.4: we are currently preparing a fixed build') appears in the summary, cves[].fixed and the Fixes paragraph with no 'as of 2026-12-03' (the date the advisory was read is the only anchor). Write 'as of 2026-12-03, Acronis had no fixed build for 1.9.4'.

#8 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · "The entry now carries the CVE, Microsoft's scope and the shortened action."
  The update record's summary ends on composition narration (what the entry now carries, and a 'shortened action' the section never mentions). The changelog summary should state only what the section states.

### F13 Analytical link as fact

#4 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim 3c63be776c · "Azure API Management Classic CVE-2026-139934: secrets taken in exploited attacks, Microsoft says rotate them; NSM names Equinor and Skagerak Energi (CVSS 9.8)"
  (low confidence) The entry binds CVE-2026-139934 to the NSM-reported attacks on Equinor and Skagerak Energi, but no cited page states that link. The MSRC record (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934) says only 'Incorrect authorization in Azure API Management allows an unauthorized attacker to elevate privileges over a network ... Exploited: Yes' and never mentions NSM, Norway or the energy firms; NSM, SecurityWeek, Equinor and Skagerak print no CVE id. The match rests on Classic scope and the 2026-11-19 remediation date, an inference. State it as such in the body (for example: 'the record matches the NSM-reported exposure by tier scope and the 2026-11-19 remediation date; it does not name the Norwegian victims') or keep the title to what Microsoft's page states.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 5)

Coverage: no missed angle found
Claims: 29 in scope, 29 with a verdict row (F13 1, F3 4, ok 24)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: 43c4e6aa15
  url_or_quote: "Azure APIM Classic CVE-2026-139934 exploited, secrets exposed; Microsoft and NSM: rotate every token and secret"
  summary: "Microsoft's record conditions rotation on exposure: 'review the Azure Service Health notification ... for exposure criteria ... For exposed instances, rotate credentials and secrets stored in APIM'. Only NSM tells every APIM user 'må rullere alle tokens og secrets'. The headline gives the unconditional 'every' to Microsoft too. Reword, e.g. 'NSM: rotate every token and secret; Microsoft: rotate on exposed instances', cited to https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934 and the NSM page."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: e8fe738be5
  url_or_quote: "tells Classic-tier customers to rotate APIM secrets and the Key Vault secrets it references"
  summary: "MSRC page: 'Customers using Azure API Management Classic Developer, Basic, Standard, or Premium should review the Azure Service Health notification ... for exposure criteria and immediate recommended actions. For exposed instances, rotate credentials and secrets stored in APIM, and rotate secrets stored in Azure Key Vault that are referenced by APIM.' The summary drops the 'exposed instances' bound (the body's Update section keeps it: 'tells exposed customers to rotate'). Say Microsoft tells customers with exposed instances to rotate."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: daa682fd50
  url_or_quote: "so customers must rotate APIM secrets and the Key Vault secrets it references"
  summary: "The update record's summary states an unconditional 'must rotate' for customers; the MSRC page says 'For exposed instances, rotate credentials and secrets stored in APIM' and sends customers to the notification for exposure criteria, and the Update section itself says 'tells exposed customers'. The summary says more than the section (check 10d). Add the exposed-instance bound."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: 3c63be776c
  url_or_quote: "Azure API Management Classic CVE-2026-139934: secrets taken in exploited attacks, Microsoft says rotate them; NSM names Equinor and Skagerak Energi (CVSS 9.8)"
  summary: "(low confidence) The entry binds CVE-2026-139934 to the NSM-reported attacks on Equinor and Skagerak Energi, but no cited page states that link. The MSRC record (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934) says only 'Incorrect authorization in Azure API Management allows an unauthorized attacker to elevate privileges over a network ... Exploited: Yes' and never mentions NSM, Norway or the energy firms; NSM, SecurityWeek, Equinor and Skagerak print no CVE id. The match rests on Classic scope and the 2026-11-19 remediation date, an inference. State it as such in the body (for example: 'the record matches the NSM-reported exposure by tier scope and the 2026-11-19 remediation date; it does not name the Norwegian victims') or keep the title to what Microsoft's page states."
- code: F9
  category: surface-contradiction
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  url_or_quote: "**Exposure:** NSM's guide reads the RuntimeVersion ... lower numbers are still vulnerable ... an organisation whose instance is not updated is asked to contact the vendor"
  summary: "(low confidence) The update added cves[].fixed 'platform remediated by Microsoft on 2026-11-19, no update to install' from the MSRC page ('Why is there no downloadable security update? Microsoft remediated the platform issue on November 19, 2026'), while the Exposure line (NSM, https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management: 'Lavere nummere, forsatt sårbar') still tells readers to check the RuntimeVersion patch threshold, and the Defender takeaway still opens 'patching is not the end'. The entry never reconciles customer-side patch state with a platform-side fix. Add a sentence saying how the two readings fit (or that Microsoft's page does not mention the runtime check)."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  claim_id: 7ec1c854bd
  url_or_quote: "Acronis Backup plugin for cPanel & WHM and Plesk is exploited and on CISA KEV; update to 1.9.3.1031 or 1.8.12-659"
  summary: "(low confidence) Acronis: 'Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments.' It does not say the Plesk extension is exploited, and the entry's own body says the advisory does not say 'whether the Plesk extension is exploited'. The headline (and the title's 'improper authorization exploited') reads as covering both products. Name the exploited product ('the cPanel & WHM plugin is exploited') or say the Plesk extension is affected."
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  url_or_quote: "plugin 1.9.4 has no fixed build yet"
  summary: "A status that can change (Acronis: 'If you are on version 1.9.4: we are currently preparing a fixed build') appears in the summary, cves[].fixed and the Fixes paragraph with no 'as of 2026-12-03' (the date the advisory was read is the only anchor). Write 'as of 2026-12-03, Acronis had no fixed build for 1.9.4'."
- code: F11
  category: editorial-advisory
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  url_or_quote: "The entry now carries the CVE, Microsoft's scope and the shortened action."
  summary: "The update record's summary ends on composition narration (what the entry now carries, and a 'shortened action' the section never mentions). The changelog summary should state only what the section states."
```

## Retro

Acronis SEC-12645 extract is an empty SPA shell; the jina copy had to be read and a fresh jina fetch repeated to confirm it. The scope's passages for that page were the HTML head, so the claim passages were useless there.
A shard with two entries and 29 claims needed about ten calls; per-page grep via cached bodies was enough. Nothing slowed the pass.
