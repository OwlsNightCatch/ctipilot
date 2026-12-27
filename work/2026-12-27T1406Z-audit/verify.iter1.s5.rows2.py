import sys; sys.path.insert(0,"/home/user/ctipilot/work/2026-12-27T1406Z-audit")
import importlib.util
sp=importlib.util.spec_from_file_location("a","/home/user/ctipilot/work/2026-12-27T1406Z-audit/verify.iter1.s5.add.py"); a=importlib.util.module_from_spec(sp); sp.loader.exec_module(a)
AB="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2"
SF="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-sftunn-codex-c3O4Jft2"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
TAL="https://blog.talosintelligence.com/fmc-ongoing-exploitation/"
a.add([
("1a3d6edf46","ok",AB,"First Fixed Release 7.0 and earlier 7.0.10 7.2 7.2.12 7.4 7.4.8 7.6 7.6.6 7.7 7.7.13 10.0 10.0.2 10.1 10.1.0"),
("95fb9f78cd","ok",SF,"Cisco has confirmed that this vulnerability does not affect Cisco Secure Firewall Adaptive Security Appliance (ASA) Software or Cisco Secure Firewall Threat Defense (FTD) Software."),
("103b5df85a","ok",KEV,"\"dateAdded\": \"2026-09-09\" ... \"dueDate\": \"2026-09-12\" (CVE-2026-20079 row)"),
("37844c4857","ok",AB,"Updated to indicate that active exploitation has been observed. (revision 2.5 row, dated 2026-SEP-16, after the 2026-09-10 section)"),
("dbec271b38","ok",TAL,"followed by the deployment of the Qilin ransomware on selected endpoints."),
("2f90f0990d","ok",SF,"A successful exploit could allow the attacker to write a file to the device that is executed with *root* privileges."),
("ad0cd273f5","ok",SF,"To exploit this vulnerability, the attacker must have valid user credentials on the affected device."),
("49a8144176","ok",TAL,"Talos is further disclosing a third cluster of malicious activity on an FMC instance, attributed to UAT-11988, who we assess with high confidence is a ransomware operator."),
("bb2037b308","ok",None,"git diff of the entry: the 2026-09-18 section read 'adding two more critical, unauthenticated-adjacent root-RCE flaws' before this fire"),
])
