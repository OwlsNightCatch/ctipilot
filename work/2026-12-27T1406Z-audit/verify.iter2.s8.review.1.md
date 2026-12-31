# review entries/2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 6/6, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    CVE-2026-53359 — Linux KVM/x86 "Januscape": shadow-MMU use-after-free enables guest-to-host VM
    6    escape on Intel and AMD
    7  headline: >
    8    Januscape (CVE-2026-53359): KVM shadow-MMU UAF gives a guest root a host escape where nested
    9    virtualization is exposed
   10  summary: >
   11    Januscape (CVE-2026-53359) is a use-after-free in the KVM/x86 shadow-MMU emulation
   12    (arch/x86/kvm/mmu/mmu.c) that lay dormant in the Linux kernel for ~16 years and lets a root user
   13    inside a KVM guest escape to the host on both Intel and AMD, where the host exposes nested
   14    virtualization to that guest. A public PoC panics the host
   15    kernel (DoS against every co-tenant); a working host-RCE exploit exists but is withheld. Fixed
   16    upstream 2026-06-16 — patch KVM host kernels to the fixed trains now. Turning nested
   17    virtualization off for a guest closes the escape path until then.
   18  discovered_at: "2026-07-09T04:32:59Z"
   19  updated_at: "2026-08-08T04:47:00Z"
   20  event_date: 2026-07-07
   21  run_id: 2026-07-09T0409Z-intel
   22  priority: high
   23  immediate_action: null
   24  tags:
   25    - vulnerabilities
   26    - lpe
   27    - priv-esc
   28    - poc-public
   29    - patch-available
   30    - cloud
   31  regions:
   32    - global
   33    - europe
   34  sectors:
   35    - technology
   36    - public-sector
   37    - finance
   38    - telco
   39  entities: []
   40  techniques:
   41    - T1611
   42    - T1068
   43  affected_products:
   44    - Linux Kernel (KVM/x86)
   45  cves:
   46    - id: CVE-2026-53359
   47      cvss: "8.8"
   48      epss: null
   49      type: memory-corruption
   50      vector: local
   51      auth: admin-required
   52      status:
   53        - poc-public
   54        - patch-available
   55      affected: >
   56        Linux KVM/x86 hosts before the fix, on Intel and AMD, that expose nested virtualization to a
   57        guest; also local root for an unprivileged host user where /dev/kvm is world-writable, as on RHEL
   58      fixed: upstream commit 81ccda30b4e8 (2026-06-16)
   59    - id: CVE-2026-64561
   60      cvss: "8.8"
   61      epss: null
   62      type: memory-corruption
   63      vector: local
   64      auth: admin-required
   65      status:
   66        - poc-public
   67        - patch-available
   68      affected: >
   69        Linux KVM/x86 hosts before the fix; exploitable only where nested virtualization is enabled, and
   70        on Intel only where EPT page-walk lengths 4 and 5 are exposed to L1
   71      fixed: >
   72        upstream commit 2abd5287f083 (carried in the stable trees CCB lists); confirm the running host
   73        kernel carries the backport
   74  sources:
        … 5 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 75-94
   95  closed_sources: []
   96  evidence:
        … 6 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 97-108
  109  verification: multi-source
  110  sourcing_note: null
  111  confidence: high
  112  references: []
  113  deep_dive: false
  114  deep_dive_category: null
  115  org_triage: null
  116  classification:
  117    reliability: B
  118    credibility: 2
  119  watchlist_hit: false
  120  actions:
  121    - "On multi-tenant KVM estates, treat any unexplained host kernel panic/reboot that co-occurs with a single tenant's VM activity as a possible exploitation signal and preserve the host for forensics."
  122    - "Patch KVM host kernels so they carry both fixes (Januscape commit 81ccda30b4e8 of 2026-06-16 and Zapscape commit 2abd5287f083), and confirm that your distribution's stable kernel includes the backports: a patched guest on an unpatched host is still exposed. On hosts with local users, check whether /dev/kvm is world-writable, as it is on RHEL, because Januscape is then also a local root exploit."
  123    - "Turn nested virtualization off for every tenant and workload that does not explicitly need it; where it must stay on for Intel guests, restrict exposure of EPT page-walk lengths 4 and 5 to L1, which is Zapscape's stated precondition."
  124  updates:
  125  … 2026-08-08T04:47:00Z update: A second use-after-free in the KVM/x86 shadow MMU, Zapscape (CVE-2026-64561), was assigned on 2026-08-04 and carried to European constituents by Belgium's Centre for Cybersecurity on 2026-08-07 in a "Patch Immediately" advisory that covers it alongside Januscape (CVE-2026-53359), the 2010-vintage bug this pipeline covered on 2026-07-09. Both are CVSS 8.8 and both let a root user inside a guest run commands on the host. Zapscape lives in the recursive zap path that runs during MMU page-quota reclaim, needs nested virtualization, and on Intel additionally requires EPT page-walk lengths 4 and 5 exposed to L1 — on AMD there is no such constraint. CCB notes RHEL-class distributions can let an unprivileged guest user reach guest root in the first place.
  149    - at: "2026-12-31T07:44:21Z"
  150      run_id: 2026-12-27T1406Z-audit
  151      type: correction
  152      summary: >
  153        Only a guest that has nested virtualization exposed can use Januscape. Where `/dev/kvm` is
  154        world-writable, as on RHEL, an unprivileged host user can use the flaw as a local root exploit.
  155      fields: [actions, body, classification, cves, headline, summary]
  156  migrated_from: null
  157  ---
  158  
  159  Researcher Hyunwoo Kim (V4bel) disclosed **Januscape (CVE-2026-53359)**, a use-after-free in the shadow-MMU emulation of KVM/x86 (`arch/x86/kvm/mmu/mmu.c`) whose root cause traces to a 2010 commit — roughly 16 years dormant before the fix landed upstream on 16 June 2026 ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/linux/new-januscape-linux-kernel-flaw-allows-vm-escape-on-intel-amd-devices/)). The bug fires when `kvm_mmu_get_child_sp()` reuses a shadow page without comparing its role, producing a mismatched direct/indirect flag and an incorrect GFN computation; orphaned rmap entries survive memslot deletion and are later dereferenced after the backing memory is freed ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). The upstream fix is commit `81ccda30b4e8` (16 June 2026); the researcher gives the vulnerable range as commit `2032a93d66fa` (2010-08-01) through that fix ([kernel.org, 2026-06-16](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=81ccda30b4e8); [V4bel, 2026-07-07](https://github.com/V4bel/Januscape)).
  160  
  161  This is a genuine **guest-to-host escape** with one condition: the host must expose nested virtualization to the guest ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). A root user inside such a guest can trigger the UAF from purely guest-side actions, on both Intel and AMD hosts — the researcher calls it "the first guest-to-host exploit research triggerable on both" vendors ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). Januscape was submitted as a live 0-day against Google's kvmCTF program. A public PoC that panics the host kernel — a denial of service against every co-tenant on the same physical host — is released; a full working host-compromise/RCE exploit exists but the researcher is deliberately withholding it ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/linux/new-januscape-linux-kernel-flaw-allows-vm-escape-on-intel-amd-devices/)). Mapped to `T1611 Escape to Host`. There is a second exposure without any guest: where `/dev/kvm` is world-writable, as on RHEL, an unprivileged user of the host can use the flaw to gain root ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)).
  162  
  163  **Defender takeaway:** any Swiss/EU public-sector or critical-infrastructure estate running KVM-backed private cloud or renting KVM capacity is in scope where nested virtualization is exposed to guests — a single hostile tenant (or a tenant whose guest root is compromised) can take down or take over the physical host. Prioritise the host-kernel patch above (guest patching does not help), and until every KVM host is on a fixed train, watch for host kernel-panic/oops events correlated with one tenant's VM as the DoS signature; not-yet-public RCE would surface as unexpected host-level process execution or new host accounts with no corresponding admin action.
  164  
  165  ## Update — 2026-08-08T04:47:00Z
  166  
  167  Januscape has a sibling. Zapscape (CVE-2026-64561) was assigned on 2026-08-04 and is a use-after-free in the same KVM/x86 shadow MMU, but in a different path: where Januscape came from shadow-page role confusion, Zapscape fires when a guest using nested virtualization makes KVM recursively *zap* a root shadow page that is still in use during MMU page-quota reclaim, leaving KVM handling a fault on a root that has already been invalidated ([V4bel, 2026-08-06](https://github.com/V4bel/Zapscape/blob/main/assets/write-up.md)). The upstream fix, commit `2abd5287f083`, moves the stale-root check after `make_mmu_pages_available()` ([V4bel, 2026-08-06](https://github.com/V4bel/Zapscape/blob/main/assets/write-up.md)).
  168  
  169  Belgium's Centre for Cybersecurity turned the pair into a single operational instruction on 2026-08-07, publishing a "Patch Immediately" advisory that treats both CVEs together, scores each CVSS 8.8 (`AV:L/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`), and states that they "can let an attacker run commands on the host by escaping the guest virtual machine, this can lead to a full system compromise since the attacker can escape the virtual environment" ([CCB, 2026-08-07](https://ccb.belgium.be/advisories/warning-vm-escape-vulnerabilities-kvm-patch-immediately)).
  170  
  171  Two preconditions decide who is actually exposed, and they differ between the two bugs. Januscape "can be triggered on Intel without any particular constraint as long as nested virtualization is enabled, but Zapscape requires that both EPT page walk length 4 and 5 be exposed to L1 on Intel. On AMD there is no such constraint" ([V4bel, 2026-08-06](https://github.com/V4bel/Zapscape/blob/main/assets/write-up.md)); CCB states Zapscape "can only be exploited by attackers with root privileges and systems with Intel architecture need both EPT page walk length 4 and 5 exposed to L1" ([CCB, 2026-08-07](https://ccb.belgium.be/advisories/warning-vm-escape-vulnerabilities-kvm-patch-immediately)). The guest-root precondition sounds like a high bar and often is not: on a public cloud a tenant usually has root in its own VM ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). CCB's remark that "Distributions like RHEL can allow an unprivileged user to gain root privileges" ([CCB, 2026-08-07](https://ccb.belgium.be/advisories/warning-vm-escape-vulnerabilities-kvm-patch-immediately)) concerns the host, where a world-writable `/dev/kvm` turns Januscape into a local root exploit ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). The researcher's current public demonstration runs on AMD nested SVM/NPT ([V4bel, 2026-08-06](https://github.com/V4bel/Zapscape/blob/main/assets/write-up.md)).
  172  
  173  **Defender takeaway:** the July entry's advice was to patch host kernels for one bug; the estate now needs both fixes, and the exposure question is no longer only "which kernel" but "which of my hosts hand nested virtualization to a workload that does not need it". For European public-sector and critical-infrastructure operators running KVM-backed private cloud or renting KVM capacity, nested virtualization is the single toggle that removes both bugs' reachability from a guest. **Triage:** exploitation of a shadow-MMU use-after-free surfaces on the host, not in the guest — an unexplained host kernel panic or oops correlated with one tenant's VM activity is the signal, and it is distinguishable from ordinary instability by that correlation: routine host crashes do not repeat against the same guest. Preserve the host for forensics rather than rebooting it back into service. Neither CCB nor the researcher reports in-the-wild exploitation of either CVE.
  174  
  175  ## Correction — 2026-12-31T07:44:21Z
  176  
  177  Only a guest that has nested virtualization exposed can use Januscape ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). Turning nested virtualization off for untrusted guests is therefore an interim measure on a host that cannot be patched yet. CCB's sentence about distributions like RHEL concerns the host: where `/dev/kvm` is world-writable, an unprivileged host user can use the flaw as a local root exploit ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). Such shared hosts need the kernel fix even when they run no guests.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8,2 +8,2 @@ headline: >
  Januscape (CVE-2026-53359):[-16-year-old-] KVM shadow-MMU UAF gives a guest root a host escape [-on-]
[-  both Intel and AMD-]{+where nested+}
{+  virtualization is exposed+}
@@ -13 +13,2 @@ summary: >
  inside [-any-]{+a+} KVM guest escape to the host on both Intel and [-AMD.-]{+AMD, where the host exposes nested+}
{+  virtualization to that guest.+} A public PoC panics the host
@@ -15,2 +16,2 @@ summary: >
… 2026-06-16 — patch KVM host kernels to the fixed trains [-now; there is no guest-side-]
[-  mitigation.-]{+now. Turning nested+}
{+  virtualization off for a guest closes the escape path until then.+}
@@ -54 +55,3 @@ cves:
    affected: [-"Linux-]{+>+}
{+      Linux+} KVM/x86 hosts before the fix, on Intel and [-AMD"-]{+AMD, that expose nested virtualization to a+}
{+      guest; also local root for an unprivileged host user where /dev/kvm is world-writable, as on RHEL+}
@@ -113 +116,3 @@ org_triage: null
classification:
  [-null-]{+reliability: B+}
{+  credibility: 2+}
@@ -116 +120,0 @@ actions:
[-  - "Patch KVM host kernels so they carry upstream commit 81ccda30b4e8 (2026-06-16) — confirm your distro's stable kernel includes the backport; this is a host-kernel fix with no guest-side workaround or config toggle."-]
@@ -118 +122 @@ actions:
… host kernels so they carry both fixes (Januscape commit 81ccda30b4e8 {+of 2026-06-16+} and Zapscape commit [-2abd5287f083) — there is no guest-side mitigation for either, so-]{+2abd5287f083), and confirm that your distribution's stable kernel includes the backports:+} a patched guest on an unpatched host is still [-exposed."-]{+exposed. On hosts with local users, check whether /dev/kvm is world-writable, as it is on RHEL, because Januscape is then also a local root exploit."+}
@@ -144,0 +149,7 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Only a guest that has nested virtualization exposed can use Januscape. Where `/dev/kvm` is+}
{+      world-writable, as on RHEL, an unprivileged host user can use the flaw as a local root exploit.+}
{+    fields: [actions, body, classification, cves, headline, summary]+}
@@ -150 +161 @@ Researcher Hyunwoo Kim (V4bel) disclosed **Januscape (CVE-2026-53359)**, a use-a
This is a genuine **guest-to-host [-escape**: a-]{+escape** with one condition: the host must expose nested virtualization to the guest ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). A+} root user inside {+such+} a[-KVM-] guest can trigger the UAF from purely guest-side actions, on … withholding it ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/linux/new-januscape-linux-kernel-flaw-allows-vm-escape-on-intel-amd-devices/)). Mapped to `T1611 Escape to Host`. {+There is a second exposure without any guest: where `/dev/kvm` is world-writable, as on RHEL, an unprivileged user of the host can use the flaw to gain root ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)).+}
@@ -152 +163 @@ This is a genuine **guest-to-host escape**: a root user inside a KVM guest can t
… KVM-backed private cloud or renting KVM capacity is in scope {+where nested virtualization is exposed to guests+} — a single hostile tenant (or a tenant whose guest …
@@ -160 +171,5 @@ Belgium's Centre for Cybersecurity turned the pair into a single operational ins
… precondition sounds like a high bar and often is not: [-CCB adds-]{+on a public cloud a tenant usually has root in its own VM ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). CCB's remark+} that "Distributions like RHEL can allow an unprivileged user to gain root [-privileges," and on rented cloud instances guest root is simply what the tenant has-]{+privileges"+} ([CCB, [-2026-08-07](https://ccb.belgium.be/advisories/warning-vm-escape-vulnerabilities-kvm-patch-immediately)).-]{+2026-08-07](https://ccb.belgium.be/advisories/warning-vm-escape-vulnerabilities-kvm-patch-immediately)) concerns the host, where a world-writable `/dev/kvm` turns Januscape into a local root exploit ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)).+} The researcher's current public demonstration runs on AMD nested SVM/NPT …

{+**Defender takeaway:** the July entry's advice was to patch host kernels for … (148 words, whole in the current state above) … service. Neither CCB nor the researcher reports in-the-wild exploitation of either CVE.+}

{+## Correction — 2026-12-31T07:44:21Z+}
@@ -162 +177 @@ Two preconditions decide who is actually exposed, and they differ between the tw
[-**Defender takeaway:** the July entry's advice was to patch host kernels for one bug; the estate now needs both fixes, and the exposure question is no longer only "which kernel" but "which of my hosts hand nested virtualization to-]{+Only+} a [-workload-]{+guest+} that [-does not need it". For European public-sector and critical-infrastructure operators running KVM-backed private cloud or renting KVM capacity,-]{+has+} nested virtualization {+exposed can use Januscape ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). Turning nested virtualization off for untrusted guests+} is [-the single toggle that removes both bugs' reachability, and it is far more often enabled by default than actually required. **Triage:** exploitation of a shadow-MMU use-after-free surfaces on the host, not in the guest —-]{+therefore+} an [-unexplained-]{+interim measure on a+} host [-kernel panic or oops correlated with one tenant's VM activity is-]{+that cannot be patched yet. CCB's sentence about distributions like RHEL concerns+} the [-signal, and it-]{+host: where `/dev/kvm`+} is [-distinguishable from ordinary instability by that correlation: routine-]{+world-writable, an unprivileged+} host [-crashes do not repeat against the same guest. Preserve-]{+user can use+} the [-host for forensics rather than rebooting it back into service. Neither CCB nor-]{+flaw as a local root exploit ([V4bel, 2026-07-07](https://github.com/V4bel/Januscape)). Such shared hosts need+} the [-researcher reports in-the-wild exploitation of either CVE.-]{+kernel fix even when they run no guests.+}
