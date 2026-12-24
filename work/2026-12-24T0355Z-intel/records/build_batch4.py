import sys
R='work/2026-12-24T0355Z-intel'
out=[]
def entry(eid, updated=False, reps=(), all_of=()):
    out.append(f'=== entry {eid}')
    if updated: out.append('type: update')
    text=open(f'entries/{eid}.md').read()
    for old,new in reps:
        n=text.count(old)
        if n!=1: sys.exit(f'{eid}: {n}x {old[:80]!r}')
        text=text.replace(old,new)
        out.extend(['--- replace',old,'--- with',new])

entry('2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland', True, [('29 confirmed such attacks since November','29 confirmed AI-agent attacks in Switzerland since November')])
E1='([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503))'
entry('2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited', True, [
 (f'and the CVE record states no lower bound {E1}',
  'and neither CVE record states a lower bound ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503); [ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494))')])
entry('2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure', True, [
 ('headline: "Samba: PoC reported for anonymous SMB leak that can expose password hashes; also fixes pre-auth AD DC LDAP overflow"',
  'headline: "Samba fixes anonymous SMB hash leak (PoC reported) and pre-auth AD DC LDAP overflow"')])
entry('2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command', False, [
 ('treat a successful mt-wizard.cgi request as possible command execution','treat a successful mt-wizard.cgi request made while the host was unpatched as possible command execution')])
RN='[STARFACE release notes, 2026-12-23](https://www.starface.de/support/de/versionhistory.php)'
FP='[Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)'
entry('2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do', False, [
 (f'Entra app secrets and directory service accounts included ({FP}).',
  f'Entra app secrets and directory service accounts included ({FP}); with STARFACE Connect, also change the system\'s hardware ID after cleanup, which renews the Connect credentials ({RN}; {FP}).'),
 ('then reinstall and rotate every stored credential at its target system.','then reinstall, rotate every stored credential at its target system and, with STARFACE Connect, change the system\'s hardware ID.'),
])
eid='2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline'
text=open(f'entries/{eid}.md').read()
old='https://status.clickdimensions.com/'; new='https://status.clickdimensions.com/incidents/ssjkfrq1f1h4'
lines=text.split('\n')
reps=[]
for i,line in enumerate(lines):
    if '"'+old+'"' in line or ']('+old+')' in line:
        j=i
        while text.count('\n'.join(lines[j:i+1]))!=1: j-=1
        block='\n'.join(lines[j:i+1])
        reps.append((block, '\n'.join(lines[j:i]+[line.replace('"'+old+'"','"'+new+'"').replace(']('+old+')',']('+new+')')])))
out.append(f'=== entry {eid}'); out.append('type: update')
for a,b in reps:
    if text.count(a)!=1: sys.exit('not unique '+a[:80])
    out.extend(['--- replace',a,'--- with',b]); text=text.replace(a,b)
open(f'{R}/records/batch.4.txt','w').write('\n'.join(out)+'\n')
print('ok', len(reps))
