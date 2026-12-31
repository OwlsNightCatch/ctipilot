import yaml
CISA='https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog'
B29='https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/'
B10='https://www.papercut.com/kb/Main/security-bulletin-dec-2026/'
ADV='https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/'
LUP='https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s'
GS='https://github.com/geoserver/geoserver/security/advisories/GHSA-5v3x-f56f-2xm8'
PV='https://previdian.com/CVE-2026-120706'
PV9='https://previdian.com/CVE-2026-94182'
ES='https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks'
S25='https://www.samba.org/samba/security/CVE-2026-125632.html'
S35='https://www.samba.org/samba/security/CVE-2026-135113.html'
DLA='https://security-tracker.debian.org/tracker/DLA-5016-1'
T35='https://security-tracker.debian.org/tracker/CVE-2026-135113'
IV='https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos'
R=[
('519768890f','ok',CISA,'CISA has added eight new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation.'),
('1036a96920','ok',B29,"Move to 26.0.8. There's no fix for these issues on 24.x or earlier."),
('ba7276800f','ok',B29,'Upgrade the Application Server and all Site Servers together. Update secondary print servers as well. Use the same release branch across the installations.'),
('04de3fc5af','ok',ES,'Treat associated credentials as exposed and rotate them'),
('8ef562bf7e','ok',B10,'The Release Station configuration changes in Steps to resolve are also required.'),
('44de3307e1','ok',B29,'unauthenticated attacker with network access and the ability to write a crafted file into a sensitive location could execute arbitrary code'),
('02ecf4303f','ok',B29,'An authenticated, non-privileged attacker with network access to the API could modify restricted configuration and integration settings.'),
('8e5f219565','ok',B29,'On servers with a scan-to-folder action configured, an attacker with privileged access and network access to the API could write files'),
('c8cecf6d7f','F17',LUP,'At 11:51:06 UTC on 29 December a PaperCut sensor of ours received an XML-RPC call on port 9191.'),
('0a1520d486','ok',LUP,'uri_path = "/rpc/providers/xmlrpc" AND body contains "registerPrinter" AND body matches (?i)function\\s+convert|java\\.lang|ProcessBuilder'),
('0edd681110','ok',LUP,'# PaperCut: script in a print-provider registration'),
('839d0fbfe9','F3',LUP,'On PaperCut, after upgrading, review the card-number conversion scripts on the approved list and any printers registered since 24 December (no device or account signs on the page)'),
('59b4554910','F3',LUP,'On PaperCut, after upgrading, review the card-number conversion scripts on the approved list and any printers registered since 24 December (no lib-ext or server.log on the page)'),
('05783ec55c','F3',LUP,'On PaperCut, after upgrading, review the card-number conversion scripts on the approved list and any printers registered since 24 December (no outbound-connection sign on the page)'),
('23309db604','ok',CISA,'CVE-2026-160619 PaperCut MF Deserialization of Untrusted Data Vulnerability'),
('d881a183f7','ok',B29,"As of 30 December 2026, 5:10pm AEDT, we haven't confirmed a subsequent wave of attacks on unpatched servers since 26.0.8 and 25.0.15 were released."),
('42fedf48fc','ok',LUP,'a Monero mining crew had a PaperCut route running from **25 December**'),
('dec062968a','ok',B29,"Please check for the new indicator of compromise (unrecognized devices), even if you've already checked your server."),
('74836c3822','F3',B29,'If something prevents you moving to version 26, 25.0.15 also contains the fixes in this bulletin.'),
('c1154c5c3d','ok',PV,'Previdian sensors have observed 12 exploitation attempts, 3 unique attacker IPs, and 3 countries targeting CVE-2026-120706.'),
('20a61df1da','ok',GS,'An unauthenticated attacker could send a WPS Execute request that causes GeoServer to make HTTP requests to other servers (SSRF), and read local files'),
('f02c577309','ok',PV,'They do not show that the target was vulnerable or that the attempt succeeded.'),
('89fa11857d','ok',GS,'This applies to installations where: The WPS extension is installed, and WPS allows anonymous access (the default).'),
('2e8a77ec00','ok',GS,'Disable the GDAL VRT driver with the environment variable `GDAL_SKIP=VRT`.'),
('c33ff135bf','ok',GS,'Package: maven org.geoserver.extension:gs-wps-core, affected <= 2.27.6, patched 2.27.7'),
('98aa54fefa','ok',PV,'First observed Dec 30, 2026; last observed Dec 31, 2026. Confidence is confirmed.'),
('11f4ba67e8','ok',GS,'A GDAL virtual raster (VRT) document supplied inline, but declared as `image/tiff`, was therefore opened by native GDAL'),
('8df666cb1a','ok',PV,'Nuclei template detected 23 Dec 2026.'),
('456c38339b','ok',GS,'GeoServer installations without native GDAL are not affected.'),
('225b28a451','ok',GS,'GDAL processes VRT source references while opening the document, including `/vsicurl/` URLs and local files.'),
('c247532009','ok',GS,'wrote inline raster input to a temporary file, and offered it to every registered raster format to find a reader.'),
('382d5abd4e','ok',PV,'12 Attempts observed / 3 Unique attacker IPs / First observed 30 Dec 2026, Last observed 31 Dec 2026 / Updated 31 Dec 2026'),
('b4b3b36987','ok',GS,'WPS GeoTIFF inputs are now read with the GeoTIFF format only, input that is not a GeoTIFF is rejected.'),
('09bd474ace','ok',GS,'and read local files accessible to the GeoServer process.'),
('a3f232ea54','ok',GS,'this includes GDAL formats, which identify files by content.'),
('2e4fbbba59','ok',CISA,'CVE-2026-94182 PaperCut NG/MF Weak Authentication Vulnerability'),
('e7eecab983','ok',PV9,'Previdian sensors recorded exploitation attempts 4 days before CISA listed it. Recorded 26 Dec 2026, added to CISA KEV on 30 Dec 2026.'),
('2a8d5e147a','ok',B10,'an unauthenticated attacker with network access to the Application Server can obtain a valid token for the Release Station XML-RPC interface.'),
('629b13fd18','F3',B10,'Fixed in: PaperCut NG/MF 26.0.7; 25.0.14 for the 25.x branch. The Release Station configuration changes in Steps to resolve are also required.'),
('202b151e5e','F17',B10,'This bulletin addresses the following security vulnerabilities affecting PaperCut NG/MF, including its Print Provider and Print Deploy components.'),
('af4b3a6100','ok',CISA,'Release Date December 30, 2026. CISA has added eight new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog'),
('e177835c61','ok',ADV,'We are aware of targeted exploitation of servers that can be reached from the internet.'),
('b40be76403','ok',PV9,'First observed Dec 18, 2026; last observed Dec 31, 2026. Listed in CISA KEV.'),
('290e1cae48','ok',CISA,'based on evidence of active exploitation. CVE-2026-94182 PaperCut NG/MF Weak Authentication Vulnerability'),
('f90c6b17f3','ok',B10,'We are not aware of any active exploitation of these vulnerabilities.'),
('17b458eee2','ok',PV9,'First observed 18 Dec 2026 \u00b7 Last observed 31 Dec 2026'),
('cc20bc2cb9','ok',B10,"All customers should apply the two Release Station configuration changes in Steps to resolve, even if they don't use Release Stations."),
('f35a11557f','ok',B10,'Fixes for all of them are available now, and we are not aware of any of them being actively exploited.'),
('1f60c63760','ok',S35,'There is no workaround.'),
('1b7bcb38e4','F3',T35,'CVE-2026-135113 page: trixie (security) | 2:4.22.11+dfsg-0+deb13u3 | fixed (the page does not name CVE-2026-125632)'),
('80786327f4','ok',S35,'CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H (9.8)'),
('cf763d5a7b','ok',DLA,'samba | source | bookworm | 2:4.17.12+dfsg-0+deb12u5'),
('94631a5c03','F3',T35,'trixie (security) | 2:4.22.11+dfsg-0+deb13u3 | fixed, on the CVE-2026-135113 page, which never names CVE-2026-125632'),
('9dea8a260b','ok',DLA,'Description: samba - security update. References: CVE-2026-125632, CVE-2026-135113 among the listed ids'),
('042d129af7','F3',T35,'CVE-2026-135113 | Pre-auth heap overflow in the AD DC LDAP server ... trixie (security) 2:4.22.11+dfsg-0+deb13u3'),
('0b4a11e5dc','ok',S25,'Password hashes and machine passwords stolen before the update stay valid after it.'),
('27de16652e','ok',T35,'bookworm (security) | 2:4.17.12+dfsg-0+deb12u5 | fixed'),
('4b0287428f','ok',IV,'The new version downloads a logo from public cloud storage and reads the current list of C2 servers from data hidden in its pixels.'),
('d8f67ed10d','ok',IV,'Older iPhones need iOS 16.7.16 or iOS 15.8.8.'),
('6efc7c5237','ok',IV,'In late December, we identified thousands of infected iPhones across more than 90 countries and territories sending data to these servers'),
('719f591cf7','ok',IV,'Search DNS and proxy logs from June 19, 2026 onward for the 25 hostnames.'),
]
yaml.safe_dump({'claims':[{'claim_id':c,'verdict':v,'source_url':u,'passage':p[:200]} for c,v,u,p in R]},open('verification.iter2.s3.claims.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
print(len(R), len(set(r[0] for r in R)))
ids=__import__('re').findall(r'^  - claim_id: "([0-9a-f]{10})"',open('scope.iter2.s3.yaml').read(),__import__('re').M)
print(len(ids), set(ids)-set(r[0] for r in R), set(r[0] for r in R)-set(ids))
