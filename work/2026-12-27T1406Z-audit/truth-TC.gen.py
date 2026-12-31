import json
C='https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/'
E1='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152448'
E2='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-23459'
E3='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-44402'
SW='https://www.securityweek.com/hackers-targeting-critical-ninja-forms-bug-that-exposes-wordpress-sites-to-takeover/'
P1='https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-34-unauthenticated-arbitrary-file-upload-vulnerability'
P2='https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-36-unauthenticated-arbitrary-file-deletion-vulnerability'
P3='https://patchstack.com/database/wordpress/plugin/locateandfilter/vulnerability/wordpress-locateandfilter-plugin-1-7-1-unauthenticated-remote-code-execution-vulnerability'
W1='https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/'
W2='https://wordpress.org/plugins/podlove-podcasting-plugin-for-wordpress/'
W3='https://wordpress.org/plugins/locateandfilter/'
r=[
('92dd286376',C,'The operator copies each webshell out of folders that the plugin cleans.'),
('54ab29585d',P3,'No official patch available'),
('0ce26e6220',C,'One request stores PHP code in a map preview setting, and a second request makes the plugin run it.'),
('939430f952',C,'A webshell answered on six sites.'),
('03e68dcc82',W1,'Hardened file upload checks and upload folder protection. (Via WPScan)'),
('2a43f4be9f',SW,'as all previous iterations are affected by the bug.'),
('154b0b661c',E2,'CVSS 3.1 base score 8.1, vector CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H.'),
('5580449e83',W2,'security: Fixed CVE-2026-13001, a remote code execution vulnerability in the image cache'),
('1d11f953b7',E1,'vulnerable to Remote Code Execution in all versions up to, and including, 1.7.1'),
('12698759a2',C,'Each attack sends unauthenticated requests to a public plugin endpoint. No attack needs a login.'),
('ba489dfc1f',C,'Twelve more host names stored an uploaded file without running it.'),
('253644159c',C,'| Locate and Filter | None | 150 probed | Webshell on 2 demo sites |'),
('a0c8b440b6',E1,'This is exploitable in two unauthenticated POST requests with no cookie or nonce required'),
('a924cd5e8b',SW,'Users are advised to upgrade to Ninja Forms'),
('08d590cfc7',P1,'Update to version 3.3.35 or later to resolve the vulnerability.'),
('ea3f7dbbd6',P2,'Update to version 3.3.37 or later to resolve the vulnerability.'),
('f299d6af95',E2,'due to insufficient file type validation that occurs when custom blacklist types are configured'),
('05ef546532',W1,'Fixed unauthenticated remote code execution via filename'),
('c03651f674',E3,'in all versions up to, and including, 4.5.1.'),
('0850c31826',W2,'Prevent SQL injection and cross-site request forgery in contributor searches.'),
('f8a4b6d712',P3,'Attackers can run any command on the server from anywhere in the world.'),
('ad3cfaab9e',W3,'This plugin has been closed as of December 4, 2026 and is not available for download.'),
('d7a9b8dd9d',C,'December 12 to December 23, 2026'),
('0d02bf2b41',C,'Every vector delivers the same file: the Alfa Team webshell, version 4.1'),
('bceb2a9601',C,'The script submits a public form with a PHP file attached, then guesses the stored file name from the server’s clock.'),
('f706490e19',C,'The scripts retry uploads as .PHTML, .php7, and .php. when a site rejects .php.'),
('39e717de81',C,'the operator uploaded the webshell again after the plugin’s hourly cleanup removed the first file.'),
('654797d21a',C,'the operator uploads an .htaccess file that turns PHP execution back on in the upload folder.'),
('c37cfea354',C,'It fetches the webshell twice, 30 seconds apart'),
('8880db1dd1',C,'They then download the webshell with wget or curl.'),
('f9bda3c467',C,'On site 1, the operator placed a second copy in /wp-content/'),
]
with open('truth-TC.claims.yaml','a') as f:
    for c,u,p in r: f.write('  - '+json.dumps({'claim_id':c,'verdict':'ok','source_url':u,'passage':p},ensure_ascii=False)+'\n')
open('truth-TC.progress','a').write('one-operator done: clean (editorial note on /wp-content/ PHP-file sweep)\n')
print(len(r))
