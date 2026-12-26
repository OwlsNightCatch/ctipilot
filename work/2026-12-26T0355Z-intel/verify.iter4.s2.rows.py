import glob, yaml
B = "/home/user/ctipilot/work/2026-12-26T0355Z-intel/quote-bodies/"
F = "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-"
SS = "https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root"
JJ = "https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/"
EU = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-"
NC = "https://security-hub.ncsc.admin.ch/#/posts/12860"
CE = "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"
TH = "https://thehackernews.com/2026/08/forminator-wordpress-flaw-can-enable.html"
MW = "https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864"
WEF = "https://www.weforum.org/meetings/world-economic-forum-annual-meeting-2027/"
body = {F+"878807":"6bde93ad22d9b9dc", F+"878808":"95ced89279947a45", F+"878809":"22da8dea3049d05e", F+"878810":"135f7b43361e58cf",
        F+"878811":"139917c5349e5861", F+"878896":"004e2df0c2d455e8", F+"878881":"5a9585b068f18b63", F+"878885":"a4f56ecc74b02797",
        SS:"f97e61c545ad606f", JJ:"9c1d3cd63c6342a5", EU+"164548":"6013be727434aa9c", EU+"164547":"22e39fcac3aac2a1",
        EU+"164550":"c535e434b4b77ff5", EU+"164549":"a7ce5b41fb56756b", NC:"a3a28bba357ece4a", CE:"5433d97ab802b45a",
        TH:"bb6165d0f263ac04", MW:"501a6aeacfe193f1", WEF:"3b18b84edc6cacd8"}
rows = [
 ("76608f07b9", SS, "Proxmox VE 8 reached end of support in August 2026, and we found no fixed package for it in the `pve-no-subscription` repository as of December 24, 2026."),
 ("8cebf5d44f", F+"878896", "The issues allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host."),
 ("0ad3c4b6e1", F+"878881", "Additionally, Proxmox Backup Server and Proxmox Datacenter Manager did not verify expiry settings at the PAM level"),
 ("ba19ec3e50", SS, "On Proxmox VE 8, we found no fixed package to install. Apply steps 4 and 5, and move to Proxmox VE 9, because Proxmox VE 8 is no longer supported."),
 ("0120c5c646", EU+"164548", "CVSS 4.0 base score 9.4, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N"),
 ("9ecd13e665", EU+"164547", "CVSS 4.0 base score 5.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:L"),
 ("af35a1e8d4", SS, "Through 0.9.15, per the CVE record. The advisory confirms the flawed code in 0.9.9 through 0.9.15. | Fixed on the main branch. No fixed release as of December 24."),
 ("d2a19511ba", EU+"164550", "Affected products: Proxmox Server Solutions GmbH vncterm <1.9.3."),
 ("fd5ec4b1fe", EU+"164549", "Proxmox VE spiceterm before 3.4.3 contains an out-of-bounds write vulnerability in its CSI escape sequence parser"),
 ("d09e1339e8", F+"878807", "Missing protetions against symlinks planted by a malicious container during the execution of the DHCP client for containers using host-managed DHCP"),
 ("be0be943d7", F+"878808", "Incomplete validation of the NBD URI returned by the target of a remote migration could trick the source node into writing VM disk contents into arbitrary host paths."),
 ("26cbc7612f", F+"878809", "could prepare and restore a container backup archive in .tar format containing specially crafted symlinks. Missing protections against path escapes could lead to information leaks."),
 ("45faaf2b33", F+"878810", "The restore code for VM backups in the legacy tar format was missing ACL checks for the target storage."),
 ("95d6b1b7b0", F+"878811", "Different splitting behaviour in different parsers handling PVE SDN subnet identifiers could be abused to trick a PVE host into executing arbitrary commands."),
 ("67be0101b7", SS, "This command lists only requests above one billion pixels, far beyond any real window."),
 ("3b326db670", JJ, "- `dpkg -V vncterm` reports no change on these hosts."),
 ("74cb589746", F+"878885", "Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm."),
 ("167e351268", SS, "Proxmox's advisory does not mention Proxmox VE 8. Treat it as affected."),
 ("5b43588685", SS, "xterm.js is the default viewer for containers, but that is not a mitigation: a user with `VM.Console` can request a SPICE console directly through the API."),
 ("7b8f98456d", SS, "We checked the `pve-no-subscription` package indexes on December 24, 2026. The `pve-enterprise` repository needs a subscription, so we could not check it."),
 ("b3601d41ec", SS, "| Proxmox VE 7 (bullseye) | `spiceterm` 3.2-2, `vncterm` 1.7-1 | No fixed package found |"),
 ("817f141c7d", SS, "A console that was open during the upgrade keeps running the old code until it is closed."),
 ("13aac00746", NC, "CVE-2026-15748 CVSS3.1: 9.8 (CRITICAL) - Arbitrary file upload leading to unauthenticated remote code execution"),
 ("6222b2c0f4", CE, "| Forminator | CVE-2026-15748 | 54,029 listed; exploit sent to 23 | Webshell file stored on 2 sites |"),
 ("c6878c3902", TH, "Per the WordPress security company, the flaw is a case of arbitrary file upload that resides in the"),
 ("879307b635", CE, "Twelve more host names stored an uploaded file without running it: ten through Ninja Forms File Uploads and two through Forminator."),
 ("3e3ba2d62e", MW, "The vulnerability has been fully addressed in version 1.56.2 of the plugin."),
 ("fd04d9606a", TH, "It has been addressed in version 1.56.2 released on July 31, 2026."),
 ("65ef76dddd", NC, "**Current exploitation status**: UNKNOWN"),
 ("edd916c264", CE, "Thirteen more host names took an attacker file.** A test file ran on one healthcare development site. Twelve more host names stored an uploaded file without running it."),
 ("ae08d34e24", CE, "Of 23 Forminator sites that received the exploit, 12 ran version 1.56.2 or later."),
 ("508ce78840", CE, "**Observation period:** December 12 to December 23, 2026"),
 ("9420787a63", WEF, "# World Economic Forum Annual Meeting 2027"),
 ("f3604a1c61", WEF, "The World Economic Forum Annual Meeting returns to Davos-Klosters, Switzerland, from 18 to 22 January 2027."),
 ("b2cf98545e", WEF, "leaders from over 100 governments, 1,000 leading global companies, major international organizations"),
 ("48937bfdd4", WEF, "civil society, academia and media will come together to support ambitious thinking and decisive action on the priorities that will shape our future."),
 ("4167ac9dab", WEF, "Registration is required by 5 January 2027."),
 ("8123ac2521", WEF, "description: The World Economic Forum Annual Meeting returns to Davos-Klosters, Switzerland"),
]
out = []
for cid, url, p in rows:
    stem = body[url]
    hay = ""
    for f in glob.glob(B + stem + "*"):
        hay += open(f, errors="replace").read() + "\n"
    if p not in hay:
        print("NOT VERBATIM", cid, url, p[:80])
    if len(p) > 200:
        print("TOO LONG", cid, len(p))
    out.append({"claim_id": cid, "verdict": "ok", "source_url": url, "passage": p})
print(len(out))
with open("/home/user/ctipilot/work/2026-12-26T0355Z-intel/verification.iter4.s2.claims.yaml", "w") as fh:
    yaml.safe_dump({"claims": out}, fh, sort_keys=False, allow_unicode=True, width=1000)
