import re,yaml,sys,glob
for pat in sys.argv[1:]:
    for f in sorted(glob.glob('/home/user/ctipilot/entries/'+pat)):
        t=open(f).read(); _,fm,b=re.split(r'^---\s*$',t,maxsplit=2,flags=re.M); y=yaml.safe_load(fm)
        b=re.sub(r'\(\[[^\]]*\]\([^)]*\)(?:[;,] *\[[^\]]*\]\([^)]*\))*\)','(§)',b); b=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'[\1]',b)
        print('=====',f.split('entries/')[1],y['kind'],y['priority'],y['verification'])
        print('H:',y['headline']); print('S:',y['summary'].strip()); ia=y.get('immediate_action')
        if ia: print('IA:',ia['title'],'|',ia['action'].strip())
        for a in y.get('actions') or []: print('ACT:',a)
        print(b.strip()); print()
