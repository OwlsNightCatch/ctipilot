import json
from replay import u,R,adm,floor
from lab import *
L={141:("fix","Fixes are out: MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06. Mitel confirms eight of the 15 CVEs exploited."),
148:("check","Planted administrator accounts survive the upgrade. If you find one, treat stored credentials and certificate keys as taken."),
150:("exploited","CISA lists two more local flaws as exploited. The fixed build is now 1.9.3.1039."),
151:("action","Fortinet confirms exploitation and adds a workaround: disable HTTP and HTTPS on internet-facing interfaces until upgraded."),
152:("check","NCSC-CH lists it as actively exploited. SonicWall has not confirmed. CERT-FR published a hunt list."),
154:("action","Scanning with the public exploit has started. Datadog reproduced command execution before login."),
157:("fix","Fixes now exist for Quay 5.0 and mirror registry 2.0, the two products that had none."),
158:("affected","Released archives name a Valais staff federation, two communes and the St Bernard tunnel. None has confirmed."),
162:("fix","AK-SM 800A software 5.5.2 is out, but Danfoss does not say it closes the flaw."),
164:("check","Patching is not enough on a compromised server: delete the compilation cache, or the injected code runs again after a restart."),
165:("action","The update target moved: servers to 2026.4.2 through Hotfix 5, Agents and Probes to 2026.4.2.8."),
168:("action","Three more vCenter flaws: servers already on 9.1.2 or 8.0 U3m need another update."),
169:("affected","Cisco widens the not-affected conditions: DefaultRAGroup and SAML 2.0 single sign-on now count."),
170:("action","The patch was deployed automatically. Confirm BNSF-40690 on every appliance and check the new indicators."),
172:("fix","Trellix confirms the zero-day. Require Security Content 999.108 and HX-DMZ Hotfix 1, then run its compromise check."),
174:("action","Responders suspect it as initial access in attacks. Keycloak's logs may not show whether it was used."),
175:("affected","The commune of Liddes confirms data of several hundred people was taken. The tunnel operator reports no consequences."),
178:("check","Drupal reports more exploitation. Sites with JSON:API or GraphQL that have not updated should assume they were targeted."),
181:("fix","The fix exists: AK-SM 800A software 5.5.2 closes CVE-2026-129713."),
182:("affected","CAREL confirms exploitation in November. Release 2.x is not affected. Preserve evidence before a factory reset."),
184:("action","Basel-Stadt and Basel-Landschaft restrict access from abroad to online services over the holidays."),
187:("action","Treat every credential stored in Ivanti ITSM as compromised. On-premises: suspend Anonymous User."),
190:("fix","Hyper-V systems were not offered the December update until 23 December. Confirm they have it."),
192:("exploited","CISA lists both flaws as exploited. Look for files written to the server after sign-in."),
195:("exploited","CERT-FR knows of exploitation since 5 December. A fix is available. Revoke illegitimate FIDO2 credentials."),
197:("action","BACS advises switching off internet systems nobody needs over the holidays and restricting the rest."),
198:("exploited","A third flaw is under attack: CVE-2026-139968, code execution that may need no login."),
199:("quiet","Previdian sees exploitation attempts against CVE-2026-155121. Mitel has not confirmed them."),
200:("quiet","Ubuntu fixed more kernel flavours: 20.04 HWE, linux-gke, linux-azure-fde and 16.04 with Pro.")}
def short(s,n=24):
  w=s.split(); return ' '.join(w[:n])+('…' if len(w)>n else '')
out={}
for i,x in enumerate(u):
  k,l=L.get(i,(None,None))
  if not l: k=(adm(x) or ['detail'])[0]; l=short(x['summary'])
  out.setdefault(x['id'],{})[x['at']]={'kind':k,'line':l,'resurface':bool(R[i]),'hand':i in L}
json.dump(out,open('/tmp/U1/proto/changes.json','w'),indent=1)
print([i for i in range(141,201) if R[i] and i not in L],[i for i in L if not R[i]])
print(max(len(v[1].split()) for v in L.values()),sum(len(v[1].split()) for v in L.values())/len(L))
# replaced words
import statistics as st;print(st.median(len(x['summary'].split()) for x in u))
print('inadmissible kinds',[(i,L[i][0],adm(u[i])) for i in L if L[i][0]!='quiet' and L[i][0] not in adm(u[i])])
