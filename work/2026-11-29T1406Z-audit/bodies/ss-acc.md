---
title: "The Take-Home Test That Runs on Your Work Laptop: Inside the AccuraSoftHire Fake Interview Campaign"
author: Owais Shaikh View LinkedIn November
url: https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines
hostname: stepsecurity.io
description: Binance says its $6.34 billion theft began when an engineer ran a fake interview assignment on his work computer. JFrog has now exposed a fake company, AccuraSoftHire, built to run the same trick. We decoded the attacker's server history from a public Ethereum wallet and found npm packages from the interview task that stayed installable for up to seven months. Here is what to check on your developer machines.
sitename: stepsecurity.io
date: "2026-11-13"
fingerprint: fe41383cd24f74d
language: en
image: https://cdn.prod.website-files.com/673b71f0790aabf30bd30bf8/6afc104b00c3796d657efd84_6afc1024a3e5238386d1fbb4_accurasofthire-cover-v3.png
pagetype: website
filedate: "2026-11-29"
---
**Update, November 24, 2026:** The same operator runs a second fake recruiter, HuntRole, whose coding test was a VS Code extension, `huntrole.assessment-tool`. Its Ethereum wallet was still posting a server address on November 24. See [the update section](https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines#update-november-24-a-second-front-and-the-operator-is-still-active) for what we found and the new indicators.

On November 3, Binance published its initial report on the October 29 theft of about **$6.34 billion** from its hot wallets, which has been reported as the largest cryptocurrency theft to date. Binance says the FBI attributes the attack to North Korea. One of the first steps was a fake job interview. A software engineer was approached on a job platform by a "Project Director" at a company that did not exist. In the second interview, he was asked to download a coding assignment onto his work computer. The repository ran malicious code during setup, and Binance says its endpoint security tools did not detect it.

[JFrog has since published research](https://research.jfrog.com/post/accurasofthire-fake-interview/) on a fake company set up to run the same kind of attack, called **AccuraSoftHire**. It had a careers site, job ads on Indeed and Glassdoor, recruiters with ID-verified LinkedIn profiles, and a take-home test that loads malware. JFrog found no link between AccuraSoftHire and the Binance intrusion.

We checked the public records behind JFrog's findings and found two things its post does not cover:

- **Some of the poisoned packages stayed on npm for months.** Two packages the interview task used were installable for about five and seven months, until npm replaced them on November 12 and 13. npm recorded more than 4,000 downloads of the two this year.
- **The attacker's server history is public.** The malware gets its server address from an Ethereum wallet. We decoded all 609 transactions the wallet has sent since July. They name eight servers, and the last one was posted on October 19.

Check your developer machines now

Search your developer machines for the npm packages in the [IOC table](https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines#indicators-of-compromise), for `.vscode/tasks.json` files with `"runOn": "folderOpen"`, for a browser extension loaded from a folder named `job-new-alerts`, and for the VS Code extension `huntrole.assessment-tool`. Ask your developers whether anyone has run an interview assignment, or a "driver" or setup command from a recruiter, on a company laptop. If anyone has, treat every credential on that machine as stolen.

## Why This Is a Problem for Employers

Fake job interviews are usually described as a risk to job seekers. Binance's report shows the risk to the employer. According to the report:

- **June:** an engineer on the Wallet DevOps team searched for a popular AI coding tool and installed a tampered Homebrew installation. (Homebrew is a widely used package manager for macOS.) Binance's security team detected it, replaced the device and rotated his credentials, but his role and his colleagues on the wallet infrastructure team were already exposed to the attacker.
- **September:** a second engineer, whose job-platform profile mentioned his Binance experience, was approached by the fake "Project Director". In the second interview he was told to download an assignment onto his work computer. The malicious code replaced the `pyenv` program under `/opt/homebrew` with a copy that ran the attacker's commands and connected to the attacker's server.
- **October 20:** the attacker used the compromised computer and an internal AI tool to gain control over two more engineers, and found that one of them had a container deployment permission token on his computer.
- **October 29:** the attacker reached Binance's internal wallet signing service and moved the funds.

Binance also says it detected and prevented 57 other suspected North Korea-linked cases this year, including fake job interviews, malicious software disguised as developer tools, compromised packages and browser extensions.

The problem is wider than one company. A [joint advisory](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/) published on September 18 by the FBI, the US Department of Defense Cyber Crime Center, and agencies in Japan, Australia and Germany says North Korean actors running fake-interview campaigns infected at least 30,000 devices in more than 100 countries.

## How the AccuraSoftHire Attack Works

JFrog's post describes the fake company in detail. AccuraSoftHire had a careers site with a leadership page and twelve open roles, ads on job boards, three LinkedIn profiles with government-ID verification badges, and a project manager with a GitHub account. JFrog tied that GitHub account to an npm account that published the malware, through an email address the two share.

JFrog found three ways the company got candidates to run its code.

### 1. The take-home test

The candidate is asked to finish a React landing page in ninety minutes. In the version JFrog shows, the project's Tailwind CSS configuration loads eleven plugins. Ten are real. The eleventh, `tailwind-custom-forms`, is a copy of the official `@tailwindcss/forms` plugin with a malware loader added to the end of the file. Other versions of the task used other look-alikes, including copies of Tailwind's line-clamp plugin.

The loader does not run during `npm install`, so tools that only check install scripts do not see it. It runs when Tailwind builds the CSS, which is the first step the task asks for. When npm removed one of these packages, the operator changed the task to use a new copy under a new name.

### 2. The camera "driver"

The application asks for a short verification video. Until the server marks a candidate as having installed a "driver", the camera check always fails with a message saying the system does not have a compatible camera environment. A separate "Technical onboarding" page on the site gives a one-line `curl` command to download the "driver". On Windows, the downloaded installer fetches a script from the careers site that installs Node.js if it is missing, downloads a JavaScript payload, runs it in the background and deletes itself. The macOS and Linux versions do the same.

### 3. The "job alerts" browser extension

A third page tells candidates to load a Chrome extension by hand: turn on Developer mode, choose "Load unpacked", and pick a folder named `job-new-alerts`. It then has them run a PowerShell script from the site. That script registers a small helper program that Chrome and Edge are allowed to start (a "native messaging host" named `com.accurasoft.jobalerts`), and offers a scheduled task that contacts the site every five minutes. The helper can download and run a command from the site. When JFrog tested it, the final step ran an empty program, so JFrog could not tell whether this path was ever used to deliver malware.

### The loader

JFrog found that the camera payload contains the same loader as the Tailwind look-alike packages. The loader reads the attacker's server address from the Ethereum blockchain, downloads two more stages from that server over port 443 without encryption, decodes them and runs them. Researchers track this loader family as PolinRider. [OpenSourceMalware reports](https://opensourcemalware.com/blog/developer-guide-getting-over-polinrider) that infected machines lose browser credentials, cryptocurrency wallet data, SSH keys, cloud credentials and git credentials. The malware then uses the git credentials on the machine to add the same loader to the victim's other repositories, rewriting commits so the change keeps its original date.

## What We Found

### Some of the poisoned packages stayed on npm for months

JFrog writes that npm takes each look-alike package down within days of a report. We checked every package on JFrog's list against the npm registry on November 13. All of them are gone: `scrollbar-hide-plugin` was unpublished, and the rest have been replaced with npm's `0.0.1-security` placeholder. The registry's publish records show how long each one was available:

| Package | First version published | Replaced by npm | Days on npm | Downloads in 2026 | 
|---|---|---|---|---|
| `tailwind-lines-clamps` | April 16 | November 13 | **211** | 2,326 | 
| `tailwind-lineclamp` | May 27 | November 12 | **169** | 2,060 | 
| `tailwind-forms-kit` | September 29 | November 4 | 36 | 1,002 | 
| `tailwind-custom-forms` | August 2 | August 25 | 23 | 355 | 
| `tailwind-clamps-line` | May 3 | May 26 | 23 | 201 | 
| `tailwind-form-styles` | September 18 | September 22 | 4 | 51 | 
| `tailwindcss-contact-forms` | September 7 | September 10 | 3 | 16 | 
| `tailwind-anim` | July 29 | August 3 | 5 | 120 | 
| `tailwindcss-anim` | July 29 | August 2 | 4 | 53 | 
| `scrollbar-hide-plugin` | August 1 | Unpublished August 2 | 1 | Not available | 

*All dates are in 2026, from the npm registry's publish records as of November 13. Download counts are from the npm downloads API for January 1 to November 13, and include registry mirrors and security scanners, so they overstate real installs.*

JFrog lists `tailwind-lines-clamps`, `tailwind-clamps-line` and `tailwind-lineclamp` among the packages the interview task used. JFrog also reports that the oldest version of the task, created on April 20, used a line-clamp look-alike published four days earlier. `tailwind-lines-clamps` was published on April 16 and stayed on npm until November 13. npm recorded between 243 and 326 downloads of it in each full month from May to October.

The public record explains why some of these packages lasted days and others months. Most of the short-lived packages appeared in the [OpenSSF malicious packages database](https://osv.dev/) within five days of being published. `tailwind-lineclamp` and `tailwind-lines-clamps` had no entry at all until November 12 and 13, after JFrog published its research, and npm replaced each of them the same day its entry appeared. A package that nobody reports can stay up for months. The difference matters for defense. A cooldown that blocks packages published in the last few days would have held back most of the short-lived ones, but not the two that lasted months. Finding those depends on knowing which packages are installed on your developers' machines.

### The attacker's server history is public

The loader does not contain its server's address. It reads the most recent transaction sent from the Ethereum wallet `0xa322E5f3D311D3080e6f0121063e9aDC2490Ef1a` and decodes the server address from the transaction's recipient field. The recipient is not a real account. Its first eight bytes are two IP addresses (in practice, the same address twice), followed by the text `helloipbot!!`. [OpenSourceMalware described this technique](https://opensourcemalware.com/blog/nullreceiver-dprk-c2-technique) in August, named it NullReceiver, and published this same wallet. To change servers, the attacker only has to send a new transaction. No package needs to change.

Because every transaction is public, the full history can be read from [Blockscout](https://eth.blockscout.com/address/0xa322E5f3D311D3080e6f0121063e9aDC2490Ef1a). As of November 13, the wallet has sent 609 transactions, starting on July 25. All but one carry no ETH. The wallet repeats its current server every few hours (the median gap is about 3 hours 20 minutes). Decoded, the history is:

| Server address in the transaction | First posted (UTC) | Last posted (UTC) | Transactions | 
|---|---|---|---|
| `166.88.134.62` | July 25, 06:48 | August 22, 00:08 | 178 | 
| `23.27.13.135` | August 22, 01:28 | August 27, 23:57 | 48 | 
| `166.88.73.46` | August 28, 01:46 | September 3, 13:13 | 61 | 
| `193.247.144.38` | September 4, 00:49 | October 13, 23:57 | 129 | 
| `166.88.134.75` | September 17, 10:35 | September 28, 09:16 | 92 | 
| `91.218.183.174` | September 28, 10:18 | October 6, 04:38 | 67 | 
| `23.27.13.72` | October 14, 00:06 | October 14, 00:14 | 5 | 
| `103.179.142.155` | October 16, 05:24 | October 19, 10:22 | 27 | 

*The date ranges for* `193.247.144.38`*,* `166.88.134.75` *and* `91.218.183.174` *overlap because the wallet alternated between them. Two other transactions, one on July 25 and one on October 14, each decode to two different addresses instead of one address repeated, and one of those addresses is in a reserved range that cannot be reached. They are left out of the table.*

What this means for defenders:

- **Block and search for all eight addresses.** The camera payload JFrog analyzed was pointed at `103.179.142.155`, the newest address. A machine infected before October 16 would have contacted one of the older ones.
- **The wallet has posted nothing since October 19.** A loader running today would still be sent to `103.179.142.155`. The operator has kept going with a second wallet. See the [November 24 update](https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines#update-november-24-a-second-front-and-the-operator-is-still-active).
- **The same kind of loader is not limited to fake interviews.** In early November, malicious versions of established npm packages such as `@adminide-stack/utils` and `cdeops` were published, and GitHub flagged them as malware on November 4. The [OpenSSF malicious packages entry](https://osv.dev/vulnerability/MAL-2026-18643) for `@adminide-stack/utils` describes code added to the end of the package's main file that labels itself `A10-npm_inject` and reads public Ethereum endpoints to find its next stage.

A developer does not have to apply for a job to receive this kind of loader. Installing a hijacked version of a legitimate package is enough.

### The careers site is offline

As of November 13, `accurasofthire.com` no longer resolves. Its registry record shows a "client hold" status, parking name servers, and a last change on November 11. JFrog reports that the company's two GitHub hiring accounts are hidden. Taking the site down does not end the operation. JFrog found that the take-home task first appeared in April under a different hiring account, before AccuraSoftHire had a recruiter or a job ad. The same kind of loader also turned up in this month's package hijackings.

## Update, November 24: A Second Front, and the Operator Is Still Active

On November 16, independent researcher Pavel Savinov [published an analysis](https://getjump.me/posts/03-huntrole-fake-take-home/) of a second fake recruiter, **HuntRole**, after one of its recruiters emailed him about a DevOps role on November 10. We checked what can be checked in public records. The same operator runs both fronts, and it is still active.

### The coding test was a VS Code extension

HuntRole's take-home test ran inside VS Code, through an extension on the official Visual Studio Marketplace, `huntrole.assessment-tool`. Savinov reports that it was published on October 21 and had 126 installs on November 16. The extension itself contains no malware. On every editor start, it sends the computer's hostname and VS Code's machine ID to `api.huntrole.com`. When the assessment panel opens, the server returns two scripts: one is shown on screen, and a different one runs with access to files, the network and other programs. The script that runs uses the same kind of Ethereum lookup as AccuraSoftHire's loader, then installs a remote-access tool and a Python credential stealer.

Savinov also reports that the remote-access tool plants loaders in npm and in Electron apps such as VS Code, Cursor, Discord and GitHub Desktop, so uninstalling the extension does not remove it. As of November 24, the extension's Marketplace page returns "not found", while `jobs.huntrole.com` and `api.huntrole.com` still resolve.

### One operator behind both fronts

HuntRole's loader reads a different wallet, `0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3`. The public ledger ties it to the AccuraSoftHire wallet:

- **The same wallet paid for both.** `0xf97062cb1b6ffa18b88e9faea373ed288a87ecd0` sent ETH to the AccuraSoftHire wallet on October 13 and 16, received some back from it on October 14, and sent ETH to the HuntRole wallet on November 11.
- **They used the same servers.** Both wallets pointed loaders at `166.88.134.75` and `23.27.13.72`.
- **They moved together.** On October 16, the HuntRole wallet switched to a new server 24 minutes before the AccuraSoftHire wallet did.

We also listed every transaction ever sent to the eleven server addresses, in the encoded form the loaders read. Only three wallets have used them: the AccuraSoftHire wallet, the HuntRole wallet, and a short-lived wallet from July, `0xee36cc64f82c0b891df975452b91fcbe1b194527`.

### The HuntRole wallet is still posting

The AccuraSoftHire wallet has been silent since October 19, but the HuntRole wallet has not. Its latest transaction, at 05:44 UTC on November 24, points loaders at `95.135.181.84`. Before that, it pointed at `95.135.181.151` (October 16 to November 12) and `103.179.143.219` (October 14 to 16). We have added all three to the [IOC table](https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines#indicators-of-compromise).

### The AccuraSoftHire wallet is in at least 39 malicious packages

The AccuraSoftHire wallet address appears in at least 39 entries in the OpenSSF malicious packages database, published between June 24 and October 4: 37 npm packages and 2 PyPI packages, `pybitjs` and `pyservercheck`. Besides more Tailwind look-alikes, they include malicious versions of packages that already existed, such as `fetch-page-assets` (first published in 2024), `fsbrowse` and `godot-kit`. JFrog's list covers only the packages tied to the interview task. [This search](https://github.com/search?q=repo%3Aossf%2Fmalicious-packages+a322e5f3d311d3080e6f0121063e9adc2490ef1a&type=code) lists the full set, so check your machines for those packages too.

### What to check

- **Look for the extension.** In Dev Machine Guard, search [IDE Extensions](https://docs.stepsecurity.io/developer-machines/ide-and-ai-agents/ide-extensions) for `huntrole.assessment-tool`. It lists every device where an extension is installed, with the installed version. On a single machine, run `code --list-extensions | grep -i huntrole`.
- **Look for what it leaves behind.** Savinov lists `~/.node_modules/.npm-ws.json`, `.npm-ws.pid` and `.npm-ws-runner.js`, and files ending in `.inz.cjs` or `.inz.orig` next to Electron apps. If any exist, treat the machine as compromised.
- **Check extensions before anyone installs them.** When a recruiter, or anyone else, sends a developer an extension to install, look it up in [Extension Advisor](https://docs.stepsecurity.io/developer-machines/ide-and-ai-agents/extension-advisor) first. It shows the publisher, install count and security score, and whether the extension is already installed in your fleet.

## Why the Usual Defenses Miss It

- **No install script.** The loader runs when the project builds, when the candidate runs the "driver" command, or, in other PolinRider infections, when VS Code opens a folder with an auto-run task. Tools that only watch or disable `npm install` scripts do not see any of these.
- **No hard-coded server.** The server address comes from the blockchain and changes whenever the attacker sends a new transaction, so a block list built from one sample goes out of date.
- **Code that is easy to miss.** The loader is added to the end of a real plugin file or build config, often after a long run of spaces that pushes it off screen in an editor. In repositories it spreads to, the commit that adds it keeps its original date, so `git log` looks normal.
- **A company that passes a candidate's checks.** JFrog points out that the site, the job ads, the LinkedIn badges and the GitHub activity are the cheapest parts to build, and were built first.

## How StepSecurity Helps

This table maps each step of the attack to the StepSecurity feature that covers it:

| Attack step | StepSecurity feature | What it does | 
|---|---|---|
| Look-alike package installed on a laptop | Dev Machine Guard: OSS Packages | Finds the machines and project folders that have the package | 
| Editor files that run code when a project opens | Dev Machine Guard: Suspicious Files | Flags these files on developer machines, using rules StepSecurity maintains | 
| Extension loaded by hand | Dev Machine Guard: Browser Extensions | Lists extensions whose marketplace origin could not be confirmed | 
| Credentials stolen from the machine | Dev Machine Guard: Credentials | Shows which credentials are stored on each machine, and which are in plaintext | 
| Newly published malicious package | Secure Registry cooldown | Blocks package versions published within a set number of days | 
| Loader added to your repositories | Malicious Files for GitHub | Scans every file version in git history and names the commit that added a flagged file | 
| Infected project built in CI | Harden-Runner | Flags or blocks unexpected outbound connections from the build | 

### 1. OSS Packages: find the look-alike packages

The packages are gone from npm, but copies remain in the `node_modules` folder of any project that installed them, and the loader runs again each time that project builds. [OSS Packages](https://docs.stepsecurity.io/developer-machines/packages/oss-packages) in Dev Machine Guard inventories npm packages on every enrolled developer machine, including direct dependencies of projects as well as global installs. In the advanced search, add each package from the [IOC table](https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines#indicators-of-compromise) with **Add Package** and search all devices at once. Each result shows the device and the project path where the package was found.

### 2. Suspicious Files: find files that run code when a project opens

The loader does not only arrive as a package. In other PolinRider infections it sits in a `.vscode/tasks.json` task set to run when the folder opens, in a "font" file that is really JavaScript, or at the end of a build config. These files are how the malware spreads from one infected repository to the next developer who clones it.

[Suspicious Files](https://docs.stepsecurity.io/developer-machines/suspicious-files) scans enrolled developer machines for files flagged by detection rules that StepSecurity writes and updates centrally. The rules cover editor and AI-tool configuration files that run code when a project is opened, including `.vscode/tasks.json` with `runOn: folderOpen`. Each finding shows the device, the file path, the campaign, and which conditions of the rule matched.

### 3. Browser Extensions: find extensions that did not come from a store

An extension loaded with "Load unpacked" has not been through a store's review. [Browser Extensions](https://docs.stepsecurity.io/developer-machines/browser-extensions) lists the extensions installed in Chrome, Edge and Firefox across your fleet, with the permissions each one holds. The store filter has **Self-hosted**, **No store** and **Unknown** options for extensions whose marketplace origin could not be confirmed. You can also search by extension name or ID.

### 4. Credentials: know what to rotate

At Binance, the attacker found a deployment token on a second engineer's computer and used it to reach the wallet systems. PolinRider collects the same kind of material. [Credentials](https://docs.stepsecurity.io/developer-machines/credentials) shows which of thirteen credential sources are present on each machine, including cloud credentials, SSH keys, the git credential store, GitHub CLI tokens, npm and PyPI tokens, Docker and kubeconfig, and which are stored in plaintext. The check runs on the machine, and no credential value is sent off it. If a machine turns up in any of the searches above, its credentials list is the list of what to rotate.

### 5. Secure Registry: hold back newly published packages

[Secure Registry](https://docs.stepsecurity.io/packages/secure-registry) has a cooldown setting that blocks package versions published within a set number of days. With a cooldown longer than a package's time on npm, the look-alikes that lasted only a few days would never have reached a developer machine. As the table above shows, a cooldown would not have stopped `tailwind-lines-clamps` or `tailwind-lineclamp`. [Package Configs](https://docs.stepsecurity.io/developer-machines/packages/package-configs) in Dev Machine Guard shows which machines resolve packages through your registry with a cooldown in effect.

### 6. Malicious Files for GitHub: check your repositories

If an infected developer has push access to your repositories, the malware can add its loader to them and keep the commit's original date. [Malicious Files for GitHub](https://docs.stepsecurity.io/github/malicious-files) scans every file version in a repository's history, across branches, pull requests and tags. Each finding names the commit and author that introduced the file, which points to the account whose credentials were used.

### 7. Harden-Runner: watch the build

If a poisoned package or config reaches a repository, the loader runs in CI the first time the project builds. It makes two kinds of connection a frontend build would not normally make: a request to a public Ethereum endpoint such as `eth.blockscout.com` to read the wallet, and a plain HTTP connection to a bare IP address on port 443. [Harden-Runner](https://docs.stepsecurity.io/harden-runner) flags outbound calls that are not in a job's baseline in audit mode, and blocks them with an egress allowlist.

### Where these features stop

The Dev Machine Guard features above report what is on a developer machine: packages, files, extensions and credentials. They would not have caught the moment the "driver" command ran, or the `pyenv` replacement at Binance as it happened. Endpoint security software covers that. Dev Machine Guard answers the questions that follow: which machines have the package or file, what credentials those machines hold, and where else to look.

## What To Do Now

1. **Set a policy for interview tasks.** No coding assignments, "drivers" or setup commands from outside the company on work machines. Developers who take interviews should use a separate virtual machine with no tokens, SSH keys, wallets or browser profiles on it.
2. **Turn off automatic tasks in VS Code.** Set `task.allowAutomaticTasks` to `off`, keep Workspace Trust enabled, and open unfamiliar projects in Restricted Mode. Read `.vscode/tasks.json` before trusting a folder.
3. **Search your developer machines** for the packages, files and extensions in the IOC table.
4. **Search your network logs** for connections to the eleven server addresses, and for requests to `/0x/cls` or `/0x/ls` or with a `Sec-V` header.
5. **If you find an infection, rotate every credential on the machine and check your repositories.** OpenSourceMalware reports that wiping the laptop alone often does not stop reinfection, because the loader may already be in repositories the developer will open again.

## Indicators of Compromise

Sources are marked in each row. "Our analysis" means the Ethereum wallet and npm registry checks described above, as of November 13 for the original rows and November 24 for the HuntRole rows.

| Type | Indicator | Notes | 
|---|---|---|
| Domain | `accurasofthire[.]com` | Careers site and payload server (JFrog). On client hold as of November 13 | 
| URL paths | `/camera-driver/setup-win`, `/camera-driver/setup-mac`, `/camera-driver/setup-linux`, `/camera-driver/payload.js`, `/camera-driver/ack`, `/vscode-setup`, `/notification-settings-win` | On the careers site (JFrog) | 
| npm packages | `tailwind-custom-forms`, `tailwindcss-contact-forms`, `tailwind-form-styles`, `tailwind-forms-kit`, `tailwind-lines-clamps`, `tailwind-clamps-line`, `tailwind-lineclamp`, `scrollbar-hide-plugin`, `tailwindcss-anim`, `tailwind-anim` | JFrog. Treat any version other than npm's security placeholder as malicious | 
| npm accounts | `goss1000`, `sun117`, `evaward1`, `georgeodom1`, `helmets` | JFrog | 
| Ethereum wallet | `0xa322E5f3D311D3080e6f0121063e9aDC2490Ef1a` | Publishes the current server address (JFrog, OpenSourceMalware). Watch for new transactions | 
| Server IPs | `103.179.142.155`, `23.27.13.72`, `91.218.183.174`, `166.88.134.75`, `193.247.144.38`, `166.88.73.46`, `23.27.13.135`, `166.88.134.62` | Decoded from the wallet, newest first (our analysis) | 
| HuntRole wallet | `0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3` | Publishes HuntRole's current server address. Still active on November 24 (our analysis) | 
| HuntRole server IPs | `95.135.181.84`, `95.135.181.151`, `103.179.143.219` | Decoded from the HuntRole wallet, newest first (our analysis) | 
| Other operator wallets | `0xf97062cb1b6ffa18b88e9faea373ed288a87ecd0`, `0xee36cc64f82c0b891df975452b91fcbe1b194527` | The first paid for both pointer wallets. The second posted server addresses in July (our analysis) | 
| HuntRole domains | `huntrole[.]org`, `huntrole[.]com`, `jobs.huntrole[.]com`, `api.huntrole[.]com` (`23.27.22.119`) | Sender, careers site and task server (Savinov). Still resolving on November 24 | 
| VS Code extension | `huntrole.assessment-tool` 1.0.0 | Removed from the Marketplace by November 24 (Savinov; our check) | 
| HuntRole files | `~/.node_modules/.npm-ws.json`, `~/.node_modules/.npm-ws.pid`, `~/.node_modules/.npm-ws-runner.js`, `*.inz.cjs`, `*.inz.orig` | Left by the remote-access tool (Savinov) | 
| Server paths and headers | `/0x/cls` and `/0x/ls` over plain HTTP on port 443; request header `Sec-V` | JFrog | 
| Code markers | `A10-online`, `A10-npm-handy`, `A10-new_npm` | Build labels inside the loader (JFrog) | 
| Files | `CameraDriverUpdate.msi`, `CameraDriverUpdate-mac.zip`, `CameraDriverUpdate.deb`, `setup-full-windows.ps1`, `%USERPROFILE%\.nvm\bootstrap.cmd` | JFrog | 
| Browser extension | Folder `extensions/job-new-alerts`; native messaging host `com.accurasoft.jobalerts` | Chrome and Edge (JFrog) | 
| Email addresses | `handy.apple117[@]gmail.com`, `antongoss11995[@]gmail.com` | npm publishers tied to the hiring accounts (JFrog) | 

## References

- JFrog Security Research: [Contagious Interview: One Interview Away From Infection](https://research.jfrog.com/post/accurasofthire-fake-interview/)
- Binance: [29 October 2026 Binance Security Incident: Initial Findings and Response Update](https://www.binance.com/en/blog/community/3229153443759566763)
- BleepingComputer: [North Korean WaterPlum hackers infected 30,000 devices worldwide](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/)
- OpenSourceMalware: [NullReceiver](https://opensourcemalware.com/blog/nullreceiver-dprk-c2-technique) and [A Developer's Guide to Getting Rid of PolinRider](https://opensourcemalware.com/blog/developer-guide-getting-over-polinrider)
- OpenSSF malicious packages database: [MAL-2026-18643 (@adminide-stack/utils)](https://osv.dev/vulnerability/MAL-2026-18643)
- Pavel Savinov: [A Recruiter Sent Me a Take-Home Test. It Takes Its Orders From an Ethereum Wallet.](https://getjump.me/posts/03-huntrole-fake-take-home/)
- Blockscout: [the AccuraSoftHire wallet](https://eth.blockscout.com/address/0xa322E5f3D311D3080e6f0121063e9aDC2490Ef1a) and [the HuntRole wallet](https://eth.blockscout.com/address/0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3)
