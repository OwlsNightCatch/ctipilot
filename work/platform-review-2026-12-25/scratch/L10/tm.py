"""L10 prototype: mechanical threat-map derivation. Read-only over the store."""
import re, sys, collections, math
from datetime import datetime, timedelta, timezone
from pathlib import Path
ROOT = Path("/home/user/ctipilot")
sys.path.insert(0, str(ROOT / "site"))
import content_model as cm

HOME, SECTOR, NEIGH = "switzerland", {"public-sector"}, {"dach", "europe"}
PRIO = {"critical": 4, "high": 3, "notable": 2, "routine": 1}
ENT = ("actor", "campaign", "malware", "tool")
SKIP = {"policy", "annual-report"}
HALF = {"actor": 60, "technique": 90, "vector": 90, "product_class": 45}

# first match wins, on the product key without its prefix
CLASSES = [
 ("ot-building-automation", r"siemens-(?!software-center|teamcenter|opcenter)|schneider|danfoss|copeland|dixell|johnson-controls|carel|codesys|lenze|rockwell|hms-net|wibu|b-r-aprol|proleit|vivavis|belden|deutz|cyberpower|ruggedcom"),
 ("security-management-tool", r"splunk|defender|crowdstrike|symantec|sentinel|kaspersky|avast|trend-micro|tenable|trellix|carbon-black|sophos-utm|fortisiem|fortisandbox|fortianalyzer|malware|broadcom-d|cloudsoc|clamav|secure-network-analytics"),
 ("mail-gateway", r"seppmail|barracuda-email|secure-email|fortimail|mail-gateway|mail-assure|asyncos"),
 ("mail-groupware", r"exchange|zimbra|roundcube|mdaemon|teamdavid|outlook|onlyoffice|collabora"),
 ("network-edge", r"netscaler|fortios|fortigate|fortiproxy|fortiweb|pan-os|palo-alto|sonicwall|big-ip|check-point|watchguard|ivanti-(pulse|sentry|virtual)|cisco-(secure-firewall|adaptive|firepower|expressway|ios|catalyst|duo)|routeros|draytek|zyxel|zbt|juniper|velocloud|barracuda|forti|sangoma|gl-inet|openwrt|airlock|citrix-(gateway|storefront)|digineo|wiflyer|onex|allnet"),
 ("remote-access-rmm", r"screenconnect|n-able|connectwise|beyondtrust|kace|teamviewer|anyviewer|realvnc|nomachine|netsupport|meshcentral|quick-assist|remote-management|mdm|endpoint-manager|epmm|matrix42|ninja-?one"),
 ("identity", r"entra|active-directory|keycloak|okta|auth0|identity|ping-|cas$|shibboleth|access-manager|single-sign|sso|saml|openid|1password|vault|freeradius|clearpass|internet-directory|samba"),
 ("virtualization", r"vmware|proxmox|xen|xcp|qemu|virtualbox|hyper-v"),
 ("backup-storage", r"veeam|acronis|synology|qnap|netapp|backup|ahsay|updraft"),
 ("collaboration-filetransfer", r"sharepoint|kiteworks|confluence|jira|teams|owncloud|file-transfer|ws-ftp|aspera|hfs|proftpd|onedrive|dropbox|papercut|servicenow|glpi|zammad|rocket-chat|connect$"),
 ("telephony", r"mitel|starface|unified-c|unity-|freeswitch|finesse"),
 ("web-cms", r"wordpress|joomla|drupal|typo3|magento|commerce|magnolia|craft-cms|plone|extendthemes|elementor|yootheme|adobe-(experience|campaign|cold)|geoserver|metabase|vbulletin|movable|powercms|rank-math|forminator|popup|php"),
 ("web-app-server", r"iis|apache|nginx|weblogic|tomcat|haproxy|net-framework|asp-net|spring|node-js|next-js|react|envoy|http-server|geotools"),
 ("erp-business-app", r"sap-|oracle|peoplesoft|dynamics|odoo|abacus|filemaker|siebel"),
 ("developer-supply-chain", r"gitlab|github|teamcity|jenkins|npm|pypi|python-package|docker|jfrog|gitea|forgejo|jetbrains|circleci|visual-studio|terraform|rubygems|azure-devops|bitbucket|bamboo|puppet|^git$|coder|quay|vite|snowflake-connector"),
 ("ai-platform", r"claude|codex|litellm|langflow|ollama|n8n|cursor|gemini|copilot|openai|hugging|ragflow|dify|budibase|mastra|hermes|mcp|agent|qwen|grok|bedrock|goose|activepieces|kestra|sim-ai|monai"),
 ("cloud-saas", r"microsoft-365|azure|amazon|aws|google-(workspace|calendar|docs|account)|cloud|infomaniak|snowflake|power-bi|defender-for-office"),
 ("mobile-device", r"ios|ipados|android|pixel|unisoc|adreno|watchos|tvos|visionos"),
 ("endpoint-os-browser", r"windows|macos|edge|chrome|firefox|word|powershell|lenovo|avast"),
 ("server-os", r"linux|ubuntu|debian|red-hat-enterprise|solaris|kernel|openssh|bash|cups"),
 ("database", r"sql|redis|elastic|mongodb|database"),
 ("iot-peripheral", r"xerox|dahua|axis|camera|ubiquiti|printer|fiery"),
]
CLASSES = [(c, re.compile(p)) for c, p in CLASSES]
def pclass(key):
    k = key.split(":", 1)[-1]
    for c, rx in CLASSES:
        if rx.search(k): return c
    return None

def rel(e):
    r, s = set(e.get("regions") or []), set(e.get("sectors") or [])
    h, sec = HOME in r, bool(SECTOR & s)
    if h and sec: return 3.0
    if h: return 2.0
    if NEIGH & r and sec: return 1.5
    if sec: return 1.0
    return 0.6 if ("global" in r or NEIGH & r) else 0.3

def events(e, asof):
    """(when, share) for each dated fact of the entry up to asof."""
    out = [(cm.parse_ts(e["discovered_at"]), 1.0)]
    for u in e.get("updates") or []:
        if u.get("type") == "update" and not u.get("internal"):
            out.append((cm.parse_ts(u["at"]), 0.5))
    return [(t, w) for t, w in out if t and t <= asof]

DS = cm.load_attack_dataset()["techniques"]
def vectors(e):
    v = set()
    for t in e.get("techniques") or []:
        rec = DS.get(t) or {}
        if "initial-access" in (rec.get("tactics") or []):
            v.add(t.split(".")[0])
        elif t.startswith("T1204"): v.add("T1204")
    return v

def facets(e, reg, idx):
    f = collections.defaultdict(set)
    for k in e.get("entities") or []:
        k = cm.resolve_entity_key(reg, k)
        if k.split(":")[0] in ENT: f["actor"].add(k)
    f["technique"] = {t for t in e.get("techniques") or []}
    f["vector"] = vectors(e)
    f["product_class"] = {c for c in (pclass(k) for k in cm.entry_product_keys(e, idx)) if c}
    return f

def build(es, reg, asof, use_rel=True, half=None, idx=None, max_age=365, v=2, minn=1):
    half = half or HALF
    idx = idx or cm.product_alias_index(reg)
    out = {d: collections.defaultdict(lambda: {"score": 0.0, "n": 0, "home": 0, "ids": []}) for d in HALF}
    for e in es:
        if e["kind"] in SKIP: continue
        ev = events(e, asof)
        if not ev: continue
        if (asof - max(t for t, _ in ev)).days > max_age: continue
        base = PRIO[e["priority"]] * (rel(e) if use_rel else 1.0)
        fs = facets(e, reg, idx)
        for d, keys in fs.items():
            dec = [s * 0.5 ** ((asof - t).total_seconds() / 86400 / half[d]) for t, s in ev]
            # v2: an entry counts once, at its freshest dated fact, and its weight is shared by the keys it names
            w = base * (sum(dec) if v == 1 else 0.5 ** ((asof - max(t for t, _ in ev)).total_seconds() / 86400 / half[d]))
            if v == 2: w /= math.sqrt(max(1, len(keys)))
            for k in keys:
                r = out[d][k]
                r["score"] += w; r["n"] += 1; r["ids"].append((w, e["id"]))
                r["home"] += HOME in (e.get("regions") or [])
    if minn > 1:
        out = {d: {k: r for k, r in t.items() if r["n"] >= minn or d != "actor"} for d, t in out.items()}
    return out

def top(m, d, n): 
    return [k for k, _ in sorted(m[d].items(), key=lambda kv: (-kv[1]["score"], kv[0]))[:n]]
