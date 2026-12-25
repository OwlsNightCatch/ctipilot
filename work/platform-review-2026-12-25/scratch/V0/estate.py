import sys,json,yaml,random
ROOT='/tmp/v0/repo'
sys.path[:0]=['/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0',ROOT+'/site',ROOT+'/tools']
from load import *
import content_model as cm, threat_landscape as tl, compose_prompts as cp, scope_rules as sr
def C(name,vendor,cls,exp='internal',crit='high'): return dict(name=name,vendor=vendor,**{'class':cls},exposure=exp,criticality=crit,notes='')
# MADE-UP estate, written the way a CMDB export would name things
estate=[C('Cisco ASA','Cisco','network-edge','internet-facing'),C('NetScaler Gateway','Citrix','network-edge','internet-facing'),
C('SEPPmail','SEPPmail','mail-gateway','internet-facing'),C('Exchange Server 2019','Microsoft','mail-groupware'),
C('VMware vSphere','Broadcom','virtualization'),C('Windows Server 2022','Microsoft','server-os'),C('Windows 11','Microsoft','endpoint-os-browser'),
C('Red Hat Enterprise Linux 9','Red Hat','server-os'),C('TYPO3','TYPO3','web-cms','internet-facing'),C('Keycloak','Red Hat','identity','internet-facing'),
C('PaperCut MF','PaperCut','iot-peripheral'),C('Apple iOS','Apple','mobile-device'),C('Oracle Database','Oracle','database'),
C('IIS','Microsoft','web-app-server','internet-facing'),C('Siemens Desigo CC','Siemens','ot-building-automation'),C('Grafana','Grafana Labs','it-operations'),
C('Jira Data Center','Atlassian','collaboration-filetransfer','internet-facing'),C('TeamViewer','TeamViewer','remote-access-rmm'),
C('BIG-IP LTM','F5','network-edge','internet-facing'),C('MiVoice Business','Mitel','telephony')]
reg=yaml.load((pathlib.Path(ROOT)/'entities/registry.yaml').read_text(),Loader=yaml.CSafeLoader)
recs=reg['entities'] if 'entities' in reg else list(reg.values())
regd={r['key']:r for r in recs}
alias=cm.product_alias_index(regd); classes=tl.load_classes()
cp.validate_attack_surface({'reviewed':'2026-12-25','components':estate,'suppliers':[],'services':[]},set(classes))
idx=tl.surface_index({'components':estate})
E=[e for e in load() if str(e['discovered_at'])[:10]>='2026-11-25']; v=[e for e in E if e['kind']=='vulnerability' or e.get('cves')]
# Hand labels: indexes of last30.py whose affected product FAMILY is in the estate
truth={3:'vSphere',6:'RHEL',26:'Exchange 2019',30:'IIS/.NET, Windows Server, Desigo CC',33:'RHEL (Linux kernel)',34:'IIS, Windows Server 2022, Windows 11',36:'NetScaler, IIS',28:'TeamViewer',5:'SEPPmail',76:'SEPPmail',
 40:'Jira DC',41:'NetScaler',45:'Oracle Database',47:'TYPO3',48:'Cisco ASA',50:'RHEL (Linux kernel)',56:'Keycloak',60:'Apple iOS',63:'Grafana',69:'RHEL',72:'Apple iOS',73:'Windows',75:'PaperCut MF'}
if __name__=='__main__':
    rows=[]
    for i,e in enumerate(v):
        hn=[];hc=[]
        for p in cm.entry_product_keys(e,alias):
            slug=p.split(':',1)[1]; cid=tl.product_class(p,classes)
            f,l=tl.surface_factor({'names':idx['names'],'classes':{}},slug,cid)
            if l: hn.append(l)
            if cid in idx['classes']: hc.append(cid)
        # raw-string word match in either direction, as cp.term_hit does for exclusions
        th=[c['name'] for c in estate for p in e.get('affected_products') or [] if cp.term_hit(c['name'],p)]
        rows.append((i,e['_id'],sorted(set(hn)),sorted(set(hc)),sorted(set(th)),i in truth))
    def pr(name,f,sel):
        tp=sum(f(r) and r[5] for r in sel);fp=sum(f(r) and not r[5] for r in sel);fn=sum((not f(r)) and r[5] for r in sel)
        print(name,'n',len(sel),'tp',tp,'fp',fp,'fn',fn,'precision',round(tp/max(1,tp+fp),2),'recall',round(tp/max(1,tp+fn),2))
    random.seed(20261225); s=set(random.sample(range(len(rows)),40)); sam=[r for r in rows if r[0] in s]
    for n,sel in (('ALL',rows),('SAMPLE40',sam)):
        print(n); pr('name (surface_factor)',lambda r:bool(r[2]),sel); pr('name (term_hit)',lambda r:bool(r[4]),sel); pr('class',lambda r:bool(r[3]),sel); pr('name or class',lambda r:bool(r[2] or r[3]),sel)
    print('sample',sorted(s))
    for r in rows:
        if r[5] or r[2] or r[4]: print(r[0],r[1][11:60],'| name',r[2],'| term',r[4],'| TRUE',truth.get(r[0]),)
