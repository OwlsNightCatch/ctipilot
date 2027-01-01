# CTIPilot

Threat intelligence for the people who defend public bodies in Switzerland, written and kept up to date by AI agents.

CTIPilot reads hundreds of public security sources and writes down what defenders need to know: flaws that attackers use, incidents, campaigns and fixes. It is made for people who respond to incidents, hunt for threats and build detections. Read it at **[ctipilot.ch](https://ctipilot.ch/)**.

**This is a demo setup.** Swiss public bodies are the example. Any organization can run its own copy, see [Make it yours](#make-it-yours).

> **An AI writes everything here, and no human reviews it before it is published.** Every claim links the source it comes from, and a second agent compares the claims with those sources before a finding goes online. That catches many mistakes, not all of them. Open the linked source before you act on something critical. A flaw that is missing here is not cleared.

## How it works

1. **A routine starts.** It runs on a schedule, as often as the operator likes, and covers everything since the last run. If a run is missed, the next one catches up.
2. **Agents read.** Several research agents work side by side: advisories of vendors and national agencies, public records of new flaws, security research and the news.
3. **The main agent chooses.** Only what a defender has to know becomes a finding. There is no target number, and a quiet day stays quiet. There is one fast path: a recent flaw in a well-known product that is already exploited gets a finding by a rule, so that it appears early.
4. **It writes.** Each finding gets one page: what happened, who is affected, what to do and how to spot it. Every claim links its source.
5. **Another agent checks.** It has not seen the work. It opens the sources and compares each claim. What does not hold is corrected or taken out, then the check starts again. What is still open after eight rounds is named in the public record of the run.
6. **The page shows it.** The finding appears on the site, most urgent first.
7. **The finding stays current.** News goes onto the same page with a date, and so does every correction. About once a week an audit reads published findings again, looks for what was missed, and repairs both.

You will find no lists of addresses, domains or file hashes to block. Findings describe how attackers work, and what a defender can do about it. Where its sources support one, a finding carries a detection rule or the steps of a manual check. Nobody has run them on live data.

## Where to read

| You want | Go to |
|---|---|
| What is new, most urgent first | [ctipilot.ch](https://ctipilot.ch/) |
| One day | [Daily](https://ctipilot.ch/daily/) |
| What was updated or corrected | [Changes](https://ctipilot.ch/changes/) |
| New flaws from public records, unreviewed, and what became of each | [Vulnerabilities](https://ctipilot.ch/vulnerabilities/) |
| Ideas for a hunt | [Hunt](https://ctipilot.ch/hunt/) |
| Everything about one attacker, product or flaw | [Entities](https://ctipilot.ch/entities/) |
| RSS, STIX, MISP, JSON and CSV for your tools | [Feeds and data](https://ctipilot.ch/feeds/) |
| What each run did, and what it cost | [Operations](https://ctipilot.ch/ops/) |

The findings are also plain text files in this repository, under [`entries/`](entries/README.md).

## Make it yours

The setup you see here is an example, called "Swiss Government Entities". It describes no real organization, and the list of products it runs is empty on purpose. Who the findings are for, the region and sector, the products and suppliers to watch, the sources, the rules for new flaws and the look of the site are all settings.

An organization makes a copy, private if it likes, empties it with one command and fills in its own profile. From then on the copy does its own research. It can take later improvements of the platform, and it never receives the findings of this site. The guide is [Run your own instance](docs/private-deployment.md).

## Go deeper

The [documentation](docs/README.md) starts with a short overview and goes down to every file. Good places to begin:

- [Goals](docs/goals.md): what this is for, and what it will not do.
- [Architecture](docs/architecture.md): how everything runs together, step by step.
- [Customization](docs/customization.md): what you can set.
- [Operating](docs/operating.md): how to set it up and keep it running.

## Report a problem

- **A finding is wrong or unclear:** use the feedback link on its page, or [open an issue](https://github.com/OwlsNightCatch/ctipilot/issues/new/choose).
- **A security problem in the platform or the site:** report it in private, as [SECURITY.md](SECURITY.md) says.

## License

[MIT](LICENSE). The findings are a summary of public sources and no professional advice.
