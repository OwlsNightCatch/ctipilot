import yaml
P="/home/user/ctipilot/work/2026-12-27T1406Z-audit/verification.iter1.s5.claims.yaml"
F={
"edd278cdd8":"shows a high degree of overlap with the infrastructure used by the activity cluster publicly known as “Static Tundra” (Cisco), “Berserk Bear” (CrowdStrike)",
"fab2b6079f":"The actors scan for I nternet IP ranges with active Simple Network Management Protocol (SNMP) agents that accept common or default community strings",
"2e7be64ee2":"Example OIDs include:  1.3.6.1.4.1.9.9.96.1.1 (Cisco Config Copy)  1.3.6.1.4.1.9.9.96.1.1.1.1.5 (Config Copy Server Address",
"209f52c31f":"cybersecurity community related to this activity: • Berserk Bear • Energetic Bear • Crouching Yeti • Dragonfly • Ghost Blizzard • Static Tundra",
"d41c3d6c3c":"These scans, run via proxies, consist of SNMP Set-Requests from a spoofed IP address [T1027] containing Object Identifiers (OIDs) that instruct the SNMP agent",
"4ce4f93f4a":"The actors previously exploited at least the following CVEs [T1584.008, T1588.005, T1190, T1068]: • CVE-2018-0171 • CVE-2008-412813",
"5b9e907564":"\"cveID\": \"CVE-2008-4128\", ... \"vulnerabilityName\": \"Cisco IOS Cross-Site Request Forgery Vulnerability\", \"dateAdded\": \"2026-07-13\"",
"393bb7c908":"Talos page has no OID under 1.3.6.1.4.1.9.9.96; it carries the SNMP/TFTP chain only: The extracted configuration may reveal credentials",
"ccff9001f9":"The French intermediate and final victimology of the Turla intrusion set notably includes ministries, entities in the diplomatic, defence, justice, and technology sectors.",
"5387c9a717":"According to ESET, Sandworm has now been linked to the December 29-30th attack on Poland's energy infrastructure, which used a data wiper called DynoWiper.",
"b74690f1ac":"The French intermediate and final victimology of the Turla intrusion set notably includes ministries, entities in the diplomatic, defence, justice, and technology sectors.",
"3645d776ee":"Timestamp of the Information: 27.08.2026, 14:40",
"17a4310dd1":"Umgehung der Authentifizierung in UniFi OS-Geräten oder -Instanzen vor UniFi OS Server 5.1.37, Cloud Keys, Network Video Recorders",
"dfbfe5ca71":"created 2026-08-27 · history Published 2026-08-27",
"7e071ac8ba":"Bulletin URL returns a 'Loading Ubiquiti Community' script shell; the entry's own sourcing_note says the bulletin could not be read directly",
"a7432b96f6":"**Current exploitation status**: UNKNOWN",
"df52af4007":"After extraction, the browser is stopped and relaunched with *–restore-last-session* to avoid alerting the user",
}
s=yaml.safe_load(open(P))["claims"]
for r in s:
    if r["claim_id"] in F:
        assert len(F[r["claim_id"]])<=200,(r["claim_id"],len(F[r["claim_id"]]))
        r["passage"]=F[r["claim_id"]]
open(P,"w").write("claims:\n"+"".join("- "+yaml.safe_dump(r,default_flow_style=True,width=10000,allow_unicode=True,sort_keys=False).strip()+"\n" for r in s))
