p='/home/user/ctipilot/work/2026-12-29T0355Z-intel/findings.S3.yaml'
lines=open(p).read().split('\n')
out=[]; done=False
H='https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html'
for l in lines:
    if 'Configurations of 5.19.6 and 6.2.5 define an active ws connector' in l:
        out.append('      - { text: "The shipped configurations of 5.19.6 and 6.2.5 define an active ws connector on port 61614 across all interfaces", kind: exposure, owner: "The Hacker News", source_url: "%s", passage: "define the connector as active and listening on port 61614 across all interfaces." }' % H)
        done=True
        continue
    if '6.2.5 also ships the active ws connector' in l:
        out.append('      - { text: "In 5.19.7 and 6.2.6 the line is commented out", kind: fact, owner: "The Hacker News", source_url: "%s", passage: "In 5.19.7 and 6.2.6 the same line is commented out" }' % H)
        continue
    out.append(l)
s='\n'.join(out)
s=s.replace('Batch on https://activemq.apache.org/components/classic/security (not items):','S3 read the release configuration files of 5.19.6 and 6.2.5 (raw.githubusercontent.com/apache/activemq, tags activemq-5.19.6 and activemq-6.2.5, assembly/src/release/conf/activemq.xml): the ws connector line is active; 5.19.7 and 6.4.0 comment it out. Batch on https://activemq.apache.org/components/classic/security (not items):')
assert done
open(p,'w').write(s)
print('ok')
