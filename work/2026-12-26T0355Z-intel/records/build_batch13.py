OUT=[]
def e(i,*pairs):
    OUT.append("=== entry "+i)
    for o,n in pairs: OUT.extend(["--- replace",o,"--- with",n])
def read(p): return open("entries/"+p+".md").read()
def cut(t,a,b):
    i=t.index(a); j=t.index(b,i)+len(b); return t[i:j]

a="2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication"
t=read(a)
G="https://github.com/goauthentik/authentik/security/advisories/"
def A(x): return f"([authentik, 2026-11-25]({G}{x}))"
E30="([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330))"
E29="([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167329))"
fm_title=cut(t,'title: "',"\n").rstrip("\n")
fm_head=cut(t,'headline: "',"\n").rstrip("\n")
fm_sum=cut(t,"summary: >\n","discovered_at").replace("discovered_at","").rstrip("\n")
act=cut(t,'  - "Upgrade authentik',"updates:").replace("updates:","").rstrip("\n")
body=t[t.index("authentik fixed two authentication flaws"):t.index("**Detection:**")].rstrip("\n")
src1=f'  - url: "{G}GHSA-55mc-jpww-xm3p"'
new_src="".join(f'  - url: "{G}{x}"\n    publisher: "authentik (advisory)"\n    date: "2026-11-25"\n    role: primary\n' for x in ["GHSA-hp5v-fgcf-jhrh","GHSA-jw8g-8f5p-9pwm","GHSA-j3px-vjgh-6p6f"])
new_body=(f"authentik's 2026.5.9 and 2026.8.7 releases of 25 November fix several security flaws. Request smuggling through forwarded headers could let an attacker with network access to the server take over other active users' sessions; all deployments are affected and there is no workaround {A('GHSA-hp5v-fgcf-jhrh')}. While errors occur during policy execution, for example on a full database disk, anyone who knows a username or email address can sign in without password or second factor where policies decide whether a flow stage is shown, as in the default authentication flow {A('GHSA-jw8g-8f5p-9pwm')}. Proxy providers with non-exact Unauthenticated Paths can be bypassed {A('GHSA-j3px-vjgh-6p6f')}.\n\n"
 f"Two more flaws got CVE ids on 26 December. In nginx forward-auth mode, nginx and the proxy outpost resolve paths differently, so a crafted request can be served a protected resource {A('GHSA-55mc-jpww-xm3p')}; this is CVE-2026-160086 {E30}. A JWT from a federated OIDC source could be matched to any existing user by username alone, so whoever can get the source to issue a chosen username can act as that user wherever that provider's tokens are accepted, and the account turns into a service account {A('GHSA-6v2c-352p-ghmw')}; this is CVE-2026-160087 {E29}.\n\n"
 f"**Exposure:** releases before 2026.5.9, and 2026.8.0 to 2026.8.6 {E30}. The session takeover reaches every deployment; the other flaws need policy-driven flows, proxy providers, nginx forward-auth or federated JWT sources.")
e(a,
 (fm_title,'title: "authentik: session takeover and authentication bypasses fixed on 25 November, among them CVE-2026-160086 and CVE-2026-160087"'),
 (fm_head,'headline: "authentik releases of 25 November fix session takeover and sign-in bypasses: upgrade every deployment"'),
 (fm_sum,"summary: >\n  authentik's 25 November releases fix a session takeover affecting every deployment, plus sign-in bypasses,\n  two with CVE ids since 26 December. Upgrade to 2026.5.9 or 2026.8.7."),
 (act,'  - "Upgrade every authentik deployment to 2026.5.9 or 2026.8.7."\n  - "Until upgraded: stop using nginx forward-auth, stop federated OIDC users from setting their own username or nickname, limit Unauthenticated Paths to exact paths and keep the database disk from filling; none of this stops the session takeover."'),
 (src1,new_src+src1),
 ('evidence:\n  - quote: "Resources behind',f'evidence:\n  - quote: "An attacker with network access to the server could take over the sessions of other active users."\n    publisher: "authentik"\n    source_url: "{G}GHSA-hp5v-fgcf-jhrh"\n  - quote: "Resources behind'),
 ("Both flaws are documented by authentik's own security advisories.","The flaws are documented by authentik's own security advisories."),
 (body,new_body))

e("2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw",
 ("block port 3128 from untrusted users and networks (SPICE path only).","block port 3128 from untrusted users and networks (SPICE path only), and limit port 8006 to trusted networks."),
 ("and the xterm.js default is no mitigation, since","and the xterm.js default is no mitigation (restrict port 8006 too), since"))

e("2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina",
 ('then re-enable GINA."\nupdates:','then re-enable GINA after the hotfix."\nupdates:'),
 ("\n\n**Defender takeaway:** SEPPmail says attackers also try already-fixed flaws in older versions and urges upgrading ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).",""))

f="2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce"
e(f,
 ("Censys saw an operator exploit CVE-2026-15748 in Forminator Forms, storing webshell files on two sites\n  without running them.","Censys saw an operator exploit CVE-2026-15748 in Forminator Forms; two sites stored its webshell files\n  but did not execute them."),
 ("the exploit went to 23 Forminator sites and a webshell file was stored on two without running (","the exploit went to 23 Forminator sites; two stored a webshell file but did not execute it ("),
 (" The concrete payload pattern Wordfence publishes is omitted here.",""),
 (", which turns a plugin-version sweep into a much smaller, form-level triage",""))

e("2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition",
 ("Rocket's first notice said all releases; Rocket TE Desktop","Rocket TE Desktop"))
e("2026-12-26/adminer-unauthenticated-remote-code-execution-through",
 ("- Processes on the host started by the web server.","- Shells or other commands started by the PHP or web-server process that serves Adminer."))
e("2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command",
 ("which `LegacyAuthEnabled` can disable: check that setting is off (","which `LegacyAuthEnabled` can disable ("))
W="https://wordpress.org/plugins/podlove-podcasting-plugin-for-wordpress/"
e("2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins",
 ("Podlove to 4.5.2 or later","Podlove to 4.5.11 or later"),
 (f"fixed in 4.5.2 ([WordPress.org, 2026-12-25]({W}))",f"fixed in 4.5.2, with later releases up to 4.5.11 fixing further security flaws ([WordPress.org, 2026-12-25]({W}))"),
 ("Outbound fetches by the web server (Podlove, Locate and Filter)","Outbound fetches by the web server (Locate and Filter)"),
 ('affected_products: ["Ninja Forms", ','affected_products: ["Ninja Forms File Uploads", '),
 ('"product:ninja-forms", ','"product:ninja-forms-file-uploads", '),
 ("techniques: [T1595.002, T1190, T1505.003, T1105]","techniques: [T1595.002, T1190, T1505.003, T1105, T1027]"))

m="2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password"
AL="([MongoDB, 2026-12-22](https://www.mongodb.com/resources/products/alerts))"
RN="([MongoDB, 2026-12-03](https://www.mongodb.com/docs/ops-manager/current/release-notes/application/))"
e(m,
 (f"8.0.0 to before 8.0.25. MongoDB's alerts list further Ops Manager flaws fixed in the same releases {AL}.",
  f"8.0.0 to before 8.0.25 {AL}. MongoDB's release notes list the reset-token leak fix under 8.0.27, not 8.0.25, and show no such fix for 7.0.23 {RN}."),
 ("take it to its latest patch, at least 7.0.23 (closes CVE-2026-159120), then on to 8.0.29.","take it to its latest patch, at least 7.0.23, then on to 8.0.29."),
 ('affected: "8.0.0 to before 8.0.25; 7.0.0 to before 7.0.23 (accounts with no local password)"','affected: "8.0.0 to before 8.0.25 per MongoDB alerts (release notes put the fix in 8.0.27); 7.0.0 to before 7.0.23 (accounts with no local password)"'),
 ('fixed: "8.0.25; 7.0.23"','fixed: "8.0.25 (release notes: 8.0.27); 7.0.23"'))
open("work/2026-12-26T0355Z-intel/records/batch.13.txt","w").write("\n".join(OUT)+"\n")
