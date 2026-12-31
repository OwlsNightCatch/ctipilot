@Q=https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6
@G658=https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx
@GFM=https://github.com/php/php-src/security/advisories/GHSA-fm2m-fjf5-v3cp
@GG3=https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7
@G2F=https://github.com/php/php-src/security/advisories/GHSA-2fjv-p558-g82m
@G8M=https://github.com/php/php-src/security/advisories/GHSA-8mjj-2r7p-4hg2
@GGR=https://github.com/php/php-src/security/advisories/GHSA-gr4f-wgx5-jpfv
@GJM=https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m
@CHL=https://www.php.net/ChangeLog-8.php
@NCSC=https://security-hub.ncsc.admin.ch/#/posts/13212
@CIS=https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe
@REG=https://theregister.com/patches/2026/11/18/another-critical-php-security-release-has-dropped/5310911
@KEV=https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
@CVE=https://www.cve.org/CVERecord?id=CVE-2026-129289
@WT=https://watchtowr.com/intelligence/php-cve-2026-115560-faq/
d5cd0cb2ec|ok|@Q|PHP can fail to discard unread bytes from an HTTP request body before reusing a persistent PHP-FPM or LSAPI connection.
cf014c92ba|ok|@CHL|(PHP-FPM request smuggling through an unread HTTP request body). (CVE-2026-129289)
fe072fd70d|ok|@NCSC|Numeric CVSS scores were not published in the referenced advisories.
20552c9253|ok|@Q|Standard nginx and Apache configurations that close the FastCGI connection after each request are not affected by the demonstrated PHP-FPM attack.
24054def60|ok|@Q|Until then, disable backend connection reuse on the affected front end
957239d9f7|ok|@CVE|affected: PHP Group PHP: 0 < 8.2.36 affected; 8.3.0 < 8.3.37 affected; 8.4.0 < 8.4.28 affected; 8.5.0 < 8.5.13 affected (default unaffected)
1ca80b7949|F3|@G658|The mismatch can arise when an application changes `session.serialize_handler` to `php` before calling `session_start()`.
79394929d1|ok|@GFM|This affects the `files` session save handler, which is PHP's default.
a4d97228cd|ok|@GG3|It affects PHP 8.3 and later. PHP 8.2 does not contain the affected session filename field.
83d70493f8|ok|@G2F|every PHP 8.5 release before 8.5.13 is affected
271882930d|ok|@G8M|but `php.ini-production` sets `zend.exception_ignore_args=1` and prevents this attack path.
fe7c0e9470|ok|@GGR|In a non-thread-safe build, a diagnostic emitted during module startup can cause PHP to allocate the timezone cache in temporary startup memory.
faae9527e2|ok|@GJM|The affected delayed-cleanup path was introduced by the fix for GH-10461, first released in PHP 8.1.20 and 8.2.7.
eb9a0c962b|ok|@NCSC|(the vendor reports working exploit chains in testing, but no public PoC is referenced)
cda715deb5|ok|@CHL|Version 8.5.13
b6ee5e9ebd|ok|@Q|an unauthenticated attacker can make those bytes form a separate FastCGI request, bypass front-end routing and execute attacker-controlled PHP code with the privileges of the worker.
62cc172523|ok|@Q|Exploitation requires a front end that enables persistent backend connections and an application path that opens `php://input` without reading it fully.
c3f47a2d89|ok|@REG|In October, the PHP Foundation told The Register that it had reserved this CVE identifier for another RCE bug
fe8583f12f|ok|@GFM|PHP's file-based session handler can leave a session file containing parts of two different serialized sessions if a write is interrupted.
bfadca858f|ok|@G658|The fix disables session upload progress by default
eb888cbf0f|ok|@GG3|This is an incomplete fix for CVE-2026-109619 (GHSA-6wmf-4rv5-p3rp).
3a1f1f979b|ok|@KEV|"vulnerabilityName": "PHP Stale Internal Request-State Vulnerability",
b8cdda0235|ok|@G2F|Further scenarios have been discovered in which a fatal diagnostic during later shutdown work repopulates the global.
0efd6c0519|ok|@G8M|Remote code execution has been confirmed on PHP 8.5 and later.
fbf9d04767|ok|@GGR|The diagnostic must actually be written through PHP's file-based `error_log` path.
7c493ebf0c|ok|@GJM|to execute commands with the privileges of the FPM master, which commonly runs as root.
c5145769f1|ok|@NCSC|no public PoC is referenced
461ff8ca4d|ok|@G8M|Fatal error backtraces are enabled by default in PHP 8.5.
67632723d4|ok|@Q|This can occur in request frameworks that create an input stream before routing or authentication
886c471d32|ok|@Q|Upgrade to the fixed release for your PHP branch when it becomes available.
c025765854|ok|@GJM|affected >= 8.1.20, <= 8.1.34 · patched None
938214c56f|ok|@GFM|an application with a suitable deserialization gadget chain.
2c6d7d7d20|ok|@Q|An attacker can combine this behaviour with a malformed `multipart/form-data` body that makes PHP's multipart parser stop at a predictable position.
421054179d|ok|@G2F|As part of CVE-2026-109619 (GHSA-6wmf-4rv5-p3rp), PHP 8.5.12 fixes a generic use-after-free
5dd51def18|ok|@KEV|"cveID": "CVE-2026-109619",
5cec88a310|F3|@GG3|It affects PHP 8.3 and later. PHP 8.2 does not contain the affected session filename field.
fce1716940|ok|@NCSC|**Current exploitation status**: UNKNOWN
055343b56f|ok|@CIS|1.2 Updated advisory status to Final. Added dates for Cisco Expressway fixed releases.
ce87ae7190|ok|@CIS|Identity Services Engine (ISE) Not affected - IOS XE Software Not affected - IOS XR Software Not affected
f729d181ec|ok|@CIS|The Cisco PSIRT is not aware of any public announcements or malicious use of the vulnerability that is described in this advisory.
23deacc911|ok|@REG|but added it would not get an emergency fix like the earlier two PHP2Shell vulnerabilities
6b7fcd8cb9|ok|@NCSC|**Current exploitation status**: UNKNOWN
8fa73a8a02|ok|@WT|upstream HTTP 404 for https://watchtowr.com/intelligence/php-cve-2026-115560-faq/
52a37050b0|ok|@GG3|This is an incomplete fix for CVE-2026-109619
04d6bcdfaf|ok|@GG3|affects PHP 8.3 and later
0b9b2407e6|ok|@CIS|1.2 Updated advisory status to Final.
e9eb31be4b|ok|@REG|CVE-2026-115560 “requires a very unlikely combination of configuration and specific PHP application code
