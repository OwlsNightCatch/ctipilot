import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('replay2.py').read())
print('store-wide critical/high full matches, sets B and C')
for e in sorted(E):
    fm=E[e][0]
    if fm.get('priority') not in('critical','high'): continue
    rs=[r for r in B+C if match(r,fm.get('title','')+' '+str(fm.get('headline')),fm.get('affected_products') or [])=='full']
    if rs and (rs[0][0]=='B' or not exploited(fm)): print(' ',rs,fm['priority'],'EXPL' if exploited(fm) else 'none','susp' if susp(fm) else '',e)
import subprocess
D=['2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3','2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine','2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited','2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root','2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw','2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command','2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function','2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials']
usage={}
for r in FIRES:
    t=open(R+f'retros/{r[:10]}/{r}.md').read().split('---\n')[1]
    m=re.search(r'^  usage:\n((?:    .*\n)+)',t,re.M); u=yaml.safe_load(m.group(1))
    v=sum(x['cost_usd_est'] for x in u['by_agent'] if not re.match(r'S\d|DR|main',x['name'])); usage[r]=v/max(1,sum(claims[r].values()))
def cost(L): return sum(c.get(e,0)*usage[r] for r,c in claims.items() for e in L)
print('verifier cost of dropped set B: $%.2f'%cost(D),'over 15 fires; total verify 324.34, total 676.06')
for e in D:
    t=E[e][1]; print(e[11:60],E[e][0].get('regions'),[m.group(0) for m in re.finditer(r'.{50}(Swiss|Switzerland|Schweiz|NCSC-CH|BACS).{50}',t)][:3])
sw=E['2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api'][1]
print([m.group(0) for m in re.finditer(r'.{80}(uspected|xploit).{100}',sw)][:4]); print([ (u['at'],u['summary'][:200]) for u in E['2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api'][0]['updates']])
