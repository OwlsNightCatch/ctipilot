import yaml
W = "work/2027-01-01T0355Z-intel/"
ES = "https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments"
FX = "https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems"
FS = "https://status.foxit.com/history/inci_EjaXR3OZucx42A"
DG = "https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4"
OF = "https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214"
IT = "https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/"
CN = "https://www.cnews.fr/vie-numerique/2026-12-31/un-meme-acteur-malveillant-serait-derriere-les-cyberattaques-de-parcoursup"
WS = "https://webmin.com/security/"
VC = "https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"
NC = "https://security-hub.ncsc.admin.ch/#/posts/13450"
TN = "https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux"
rows = [
 ("e562ba7083", FS, "Foxit identified unauthorized access to certain customer integration settings and credentials in Foxit Admin Console, including SAML SSO credentials and some Microsoft Entra ID client secrets"),
 ("dafd1d1ba6", FX, "The Foxit Admin Console hotfix does not revoke existing credentials."),
 ("74d4cc5ada", FX, "attackers exploited a cross-tenant authorization vulnerability to access certain customer integration settings and credentials. Foxit also observed unauthorized sign-ins to Microsoft Entra ID"),
 ("ae1cbbcb58", ES, "Delete the client secret for any Foxit application registration in Microsoft Entra ID - Do not create a replacement secret or enter one into Foxit until it is confirmed safe to do so"),
 ("586ca3e99c", ES, "Microsoft Graph logs were available for only some of the affected organizations. In those, eSentire identified no Graph requests by the applications after these sign-ins"),
 ("588939c1fc", ES, "Application names vary, but usually contain \"Foxit\", such as \"Foxit PDF Editor\", \"Foxit SSO\" or \"Foxit Admin Console\"."),
 ("ce09ea4ed5", ES, "Deleting it may also stop Foxit user and license synchronization, and any directory synchronization that relies on the secret"),
 ("9eefb92518", ES, "Check Entra audit logs for changes including new secrets, certificates, owners, or roles and remove any that are not authorized"),
 ("f3ce83d802", FX, "activity in the Entra audit log and Microsoft Graph activity logs, and in the Azure Activity Log if it holds an Azure role. Look for data access, new credentials or permission changes."),
 ("8cfa4b9926", ES, "between 07:18 and 07:35 UTC, a single IP address belonging to the Windscribe VPN service attempted sign-ins to Foxit-related applications across multiple organizations"),
 ("52e15e0c94", FX, "If you suspect a credential was exposed, revoke it in the connected service, pause the integration, and contact Foxit Support before reconnecting."),
 ("785f8e15c2", ES, "Deleting a secret stops new tokens from being issued with it; tokens already issued keep working until they expire (approximately one hour)"),
 ("d609165e97", FX, "The information included customer integration settings, credentials associated with SAML single sign-on (SSO), and some Microsoft Entra ID client secrets used for directory synchronization."),
 ("7546e211de", FX, "Deleting the directory synchronization secret does not, by itself, disable SAML sign-in."),
 ("f6ce1cba15", ES, "On December 31st, 2026, eSentire's Threat Response Unit (TRU), through threat hunting, identified an unknown party using valid client secrets for Microsoft Entra ID applications"),
 ("a2c57a4301", DG, "la DGFiP a décidé, par précaution, de suspendre temporairement l’accès à ses applications exposées sur Internet"),
 ("ddae35b07f", DG, "y compris celles mises à la disposition de ses partenaires, jusqu’au matin du 4 janvier."),
 ("51ced116ec", CN, "Le ministère public a réuni dans une même enquête les quatre attaques, confiée à l'Office anti-cybercriminalité de la police nationale."),
 ("3795d8ae6d", IT, "Le fichier publié est une copie de la base de données de Drupal, le CMS utilisé par le site d'information"),
 ("7171969df2", OF, "un pirate informatique a revendiqué le vol de 120,4 millions de lignes de données issues du système de gestion des permis de conduire. Le hacker affirme également détenir 70 000 scans"),
 ("71eed2665a", IT, "Ils appartiennent notamment au prestataire du site, à des agences régionales de santé (ARS) et à des DREETS."),
 ("6c6471be5d", OF, "le système qui gère les demandes de permis de conduire sans qu’il y ait eu exfiltration de données. Mais immédiatement, nous avons suspendu ce service"),
 ("458b0a2ba2", CN, "Le suspect, «0xRuby», avait notamment revendiqué les attaques de l'Assemblée nationale et du site du cadastre sur le forum PwnForums et sur TikTok, a précisé le parquet."),
 ("5d646debdd", CN, "Le parquet de Paris soupçonne un «même acteur malveillant» à l'origine des récentes cyberattaques ayant visé les sites de l'Assemblée nationale, des permis de conduire (ANTS) ou encore de Parcoursup"),
 ("bab5fc93b9", VC, "This advisory is in the VulnCheck KEV database"),
 ("4de5cf0b52", WS, "and Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session without a valid login."),
 ("c01308b6f0", VC, "Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allows unauthenticated attackers to forge successful logins"),
 ("5424371d69", WS, "If the option to use full PAM conversations is active (which it is not by default), and Webmin also allows sudo logins"),
 ("c8973199c8", WS, "The fix in Webmin 2.680 could be bypassed. If the option to use full PAM conversations is active (which it is not by default), and Webmin also allows sudo logins or logins by Unix users"),
 ("3efa4afb5e", WS, "A malicious HTML email opened in the Read User Mail module can trigger actions with the permissions of the logged-in user, which means running commands as root for a Webmin administrator."),
 ("04d64a50d7", WS, "Webmin prior to 2.691 and Usermin prior to 2.591"),
 ("1bc9bac544", NC, "Check your Entra logs for ```principal sign-ins``` (\"Dienstprinzipalanmeldungen\")  from unknown IP addresses."),
 ("035f188fbc", NC, "**VIS WorkOne**, a web application for time tracking and expense solution from VIS Consulting AG."),
 ("8b907ad0d5", TN, "At the time this blog was published, we were unaware of any exploitation of glib\\*hit in the wild."),
]
claims = [{"claim_id": c, "verdict": "ok", "source_url": u, "passage": p[:200]} for c, u, p in rows]
yaml.safe_dump({"claims": claims}, open(W + "verification.iter3.s1.claims.yaml", "w"), allow_unicode=True, sort_keys=False, width=1000)

findings = [
 {"code": "F9", "category": "surface-contradiction", "class": "scope",
  "entry": "2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root",
  "url_or_quote": "main analysis: 'The project's fix says it can happen only when PAM conversation logins and PAM-only users are both enabled'",
  "summary": "The sudo-login fix left this sentence in place. The entry's Exposure line now says 'Sudo logins expose it too', and https://webmin.com/security/ (2.690 list) says 'Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session'. A reader of the analysis concludes that sudo-login servers are safe. Fix: replace the 'only when' clause, for example 'The project's fix commit names only PAM-only users ([commit]); Webmin's security page adds sudo logins ([Webmin])'."},
 {"code": "F8", "category": "needs-more-research", "class": "scope",
  "entry": "2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root",
  "url_or_quote": "updates[2027-01-01T04:36:21Z].summary: 'Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough.'",
  "summary": "The record summary does not state what its section now states: 'Besides PAM-only users, sudo logins also open the login bypass fixed in 2.690' (added after iteration 2). That widens who was exposed, so who has to check logs for earlier use, and a reader of the record alone misses it. Source: https://webmin.com/security/, 2.690 list. Fix: append 'Sudo logins, not only PAM-only users, also open the login bypass fixed in 2.690.'"},
 {"code": "F8", "category": "needs-more-research", "class": "actions",
  "entry": "2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets",
  "url_or_quote": "actions[1]: 'Review service principal sign-ins, Entra audit, Graph and Azure activity logs of the Foxit applications'; Detection: 'Entra ID service principal sign-ins of the Foxit applications from 24 November'",
  "summary": "The cited eSentire advisory asks to 'Review user and service principal sign-ins to the application' and, 'If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions'. The entry names service principal sign-ins only, so a responder skips user sign-ins through a Foxit application (eSentire names 'Foxit SSO' among them) and any session revocation. Fix: write 'user and service principal sign-ins' in actions[1] and the first Detection bullet, and add 'revoke sessions of users who signed in through it from infrastructure that is not yours'."},
]
yaml.safe_dump(findings, open(W + "verification.iter3.s1.findings.yaml", "w"), allow_unicode=True, sort_keys=False, width=1000)

notes = {
 "model": "Sonnet 5.6 (`claude-sonnet-5-6`)",
 "deltas": [
  "6 (Webmin sudo logins): confirmed in summary, affected field, Exposure and section against the 2.690 list; still wrong in the main analysis ('can happen only when ... PAM-only users', F9) and absent from the record summary (F8).",
  "7 (Foxit application registrations): confirmed fixed; actions[0], headline, summary and Exposure match eSentire's 'any Foxit application registration' and its synchronisation caveat.",
  "8 ('certain' in the registry summary): confirmed fixed.",
  "10 (token lifetime sentence): confirmed; eSentire says issued tokens work until expiry, approximately one hour.",
  "17 (CNEWS evidence quote): confirmed; whole sentence in original and translation, faithful.",
  "18 ('0xRuby published' and 'among others'): confirmed against IT-Connect and CNEWS.",
 ],
 "coverage": "no missed angle found (whole-run checks not run on a post-fix pass)",
 "retro": [
  "Cost was low: the 13 cited pages are short except the Webmin security page, which needed a section-bounded read.",
  "A fix that widens an exposure condition should also list the analysis sentence and record summary that still carry the old condition; one such prompt in the remediation step would have saved two findings.",
 ],
 "telemetry": "webfetch_calls=0 websearch_calls=0 bridge_fetches=0 urls_checked=13",
}
yaml.safe_dump(notes, open(W + "verification.iter3.s1.notes.yaml", "w"), allow_unicode=True, sort_keys=False, width=1000)
