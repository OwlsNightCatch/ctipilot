# Customization

This repository is a framework: an autonomous CTI pipeline whose intelligence
lens, look, analytics and publishing are configuration. The upstream deployment
(ctipilot.ch, the "Swiss Government Entities" example lens) is the default
parameter set. An organization that runs its own instance changes configuration
only and keeps taking upstream's improvements. How to create one, run it and
keep it current stands in [docs/private-deployment.md](private-deployment.md).
This page explains the configuration.

## The config files

| Config | Owns | Consumed by |
|---|---|---|
| [`config/org-profile.yaml`](../config/org-profile.yaml) | The **intelligence lens**: org name, sector, home region, constituency, audience register, `attack_surface` ("we run this") and `scope_exclusions` ("we do not run this"), how the Detection part is written (`detection`), closed source intelligence to ask over MCP (`intel_providers`), org-triage scheme, the NATO Admiralty classification scheme + triage-kind split, national-CERT carve-out list, policy/regulatory watch, local press, settings of the computed vulnerability layer (`vulnerability_layer`), publishing (`deployment`) | `tools/compose_prompts.py` → rendered into the `ORG-PROFILE` managed blocks of the intel-run master prompt (`prompts/cti-run.md`: mission, organization data and the `org-policy-watch` block, which also stands in the research agent), `prompts/verification.md`, and both agent definitions (`cti-research`, `cti-verification`). `site/build.py` additionally reads the `classification:` block at build time so that the rating on the site always describes the same scheme the agents were instructed to assess (NATO doctrine fallback when the profile is absent) |
| [`config/branding.yaml`](../config/branding.yaml) | The **published site**: name, wordmark, texts, logos, favicon, theme colors, fonts, RSS feed identity, sector feed slices, trend cohorts, analytics | `site/build.py` (via `site/branding_config.py`) at build time |
| [`config/product-names.yaml`](../config/product-names.yaml) | How CVE records spell a product, one id per product and vendor, their standard names (`cpe`, `purl`) and the vendor list to read. Belongs to the platform. A product it lacks goes into the `names` of your component in the profile ([how](vulnerability-layer.md#fill-the-profile)) | `tools/vuln.py` |
| [`config/well-known-products.yaml`](../config/well-known-products.yaml) | Named groups of products in wide use, for a rule to ask for. It is not what you run: that is `attack_surface`. The operator edits it, after `python3 tools/vuln.py replay --days 30 --list <file>` ([how](vulnerability-rules.md#the-product-groups)) | `tools/vuln.py`, `site/build.py` |
| [`config/vulnerability-rules.yaml`](../config/vulnerability-rules.yaml) | What happens with a flaw: which one gets an entry without triage, which becomes a lead, which is left alone, and how many reach one fire. You write your own rules here, by score, exploitation, age, product and attack surface ([guide with examples](vulnerability-rules.md)) | `tools/vuln.py`, `tools/check_run.py`, `site/build.py` |

Plus one asset directory:

| Directory | Owns |
|---|---|
| [`site/branding/`](../site/branding/README.md) | Logo/favicon files, self-hosted fonts, your own `custom.css`. Upstream ships only a README here, so it never conflicts |

**The contract:** every value has an upstream default equal to the current
ctipilot.ch deployment. An absent key (or empty string / empty list, where
documented) means "inherit upstream". The default configs build a
**byte-identical** site and compose byte-identical prompts. You change only the
values you set.

**Exception: lists without a default in the code.**
`feeds.sector_slices` and `trends.cohorts` in `config/branding.yaml`, and
`national_certs`, `policy_watch` and `deployment.site_url` in
`config/org-profile.yaml`, live ONLY in the config. The config list is the
complete set, and an empty list means none. The keys in the profile are
required, and a missing one fails validation. To change what a deployment looks
at, you edit these files only, never code and never a prompt.

## What belongs to an instance

[`config/fork-manifest.yaml`](../config/fork-manifest.yaml) classifies every
path of the repository. In short:

| Class | Examples | In an instance's review of upstream |
|---|---|---|
| platform | `tools/`, `prompts/`, `agents/`, `config/harnesses.yaml`, `site/` code, `attack/`, `docs/`, `AGENTS.md` | every change is shown and judged |
| instance | `entries/`, `runs/`, `retros/`, `state/`, `entities/registry.yaml`, `intel/`, `threat-model/` records, `README.md`, `CNAME`, `site/branding/` | never read |
| shared | the two config files, `sources/sources.json`, `.claude/memory/`, `.claude/settings.json`, workflows | the platform's part is shown: keys, recipes, the text |

An instance is a project of its own and may change every file. Its quality
audit reads what upstream changed and builds what fits into its own copy.
Nothing is merged, and nothing is sent upstream
([how](private-deployment.md#7-learn-from-upstream)). What is only yours goes
to `.claude/rules/instance-*`, `docs/decisions/`, `tools/instance/`,
`.github/workflows/instance-*` and the paths you name in `own_paths` of
`config/instance.yaml`
([list](private-deployment.md#what-is-yours-and-where-your-own-things-go)).

```bash
python3 tools/fork_sync.py init --apply    # once, in a fresh copy (a fork with content: init --adopt)
python3 tools/upstream_review.py status    # what upstream changed since the last review. It only reads
python3 tools/upstream_review.py list      # the changes nobody decided yet
```

Do not use `git merge upstream/main`. It would bring upstream's findings along.

A new config key ships empty, and empty always means the default behaviour.
The review shows each new key, and the audit adds it to your file by hand and
empty, so you decide.

## Recipes

### Corporate rebrand (colors, fonts, logos)

1. `config/branding.yaml`, section `site:`. Set `name`, `wordmark_strong` /
   `wordmark_accent`, `tagline`, `lede`, `meta_description`,
   `footer_tagline`, `copyright_note`, `url`, `github_repo`. `tagline`
   follows `name` in every page title, so it should say what the site *is*
   rather than repeat the name. `github_repo` also switches the feedback
   links on each finding and in the footer: they open an issue form in that
   repository, and an empty value hides them together with the star.
   `github_stars: "off"` leaves out the number of stars and the build's one
   call to GitHub, and keeps the links. `CTIPILOT_GITHUB_REPO` in the
   environment wins over `github_repo`, and `none` there means no repository.
   The older variable `GITHUB_REPO` is no longer read. Without a repository
   the site shows no link to its own repository and no feedback link, the
   build calls no GitHub API, and `tools/reader_issues.py` reads nothing
   ([every extra and its switch](local-runner.md#github-only-extras-and-how-each-switches-off)).
   `intro` is the first line of the live
   page, one sentence on what the site is and for whom (empty: the first sentence of `lede`). `demo_note` is the paragraph
   that calls this site an example setup: empty it in your instance. `hero_title` and
   `hero_subtitle` add a paragraph of your own under "What this is". (`footer_lede` is still a
   valid key, but no page shows it.)
2. `theme:`. Set the values you want to change, for the dark and the light look.
   Empty means the upstream design. These have an effect: the colors `bg`, `bg_elev`,
   `border`, `text`, `text_muted`, `link`, `link_hover`, `accent`, `crit`, `warn`, `ok`
   and `selection`, the fonts `sans` and `mono`, and `radius` and `topbar_h`. The
   other names in the file are still valid, but the stylesheet does not use them.
   The build writes `assets/css/branding.css` after `site.css`, so your values win
   without editing any upstream CSS.
3. Drop `logo.svg` / `favicon.svg` into `site/branding/` and reference them
   under `logo:`. Without a file the build draws the icon of the header in your accent color and
   writes `favicon.ico`, `icon.svg`, `apple-touch-icon.png`, two PNG sizes and
   `site.webmanifest`. `favicon_text` with `favicon_bg` / `favicon_fg` gives letters instead.
4. Corporate webfont: put the `.woff2` files in `site/branding/fonts/`,
   declare `@font-face` in `site/branding/custom.css`, name the family in
   `theme.fonts.sans`. The page policy allows fonts from the site itself and
   blocks every other host.
5. Leave `charts:`, `logo.footer_mark` and `logo.footer_mark_text` alone. They are
   valid keys from an earlier design, and no page uses them.
6. Verify: `python3 site/build.py && python3 site/test_build.py`, then open
   `site/_site/index.html`.

### Register the site with a search engine

1. Open the engine's console (Google Search Console, Bing Webmaster Tools), add
   your address and choose the check by HTML tag.
2. Put the value of the tag's `content` into `config/branding.yaml` → `search:`
   (`google` or `bing`), without the tag around it. The home page carries it
   after the next build. Empty values, the default, write nothing.
3. When the console accepts the site, submit `sitemap.xml`. It lists every page
   that is meant for a search result, with the day of its last change.

### Turn analytics off (or point at your own instance)

```yaml
analytics:
  provider: "none"
```

removes the tracker and the event script from every page and the Umami hosts
from the page policy. The build then checks that no analytics tag is left. `fork_sync.py init` sets this in a new instance.

With Umami on, two values under `analytics:` say what is counted. Both ship
`"on"` and take `"on"` or `"off"`:

- `human_signal`: a page view waits for the first pointer move, turn of the
  wheel, key press or touch. An automated browser that runs scripts would
  otherwise be counted as a reader. `"off"` sends the view at once.
- `events`: seven things a reader does are counted beside the page views, such
  as a copied finding, a download or a click on a link that leaves the site,
  never typed or copied text. `"off"` leaves the page views alone.

Only the host of `site.url` counts, and never a browser that reports
automation. Set `site.url` to the address your readers use, or nothing is
counted. The footer line follows these values by itself. What each event
carries: [docs/analytics.md](analytics.md#what-readers-do).

To keep Umami but use
your own Umami server, set `website_id`, `script_host` and `beacon_host` under
`analytics.umami:`. `script_file` names the tracker that the site serves
itself, a file in `site/assets/vendor/` with its hash in `HASHES` there. Leave
it empty and the pages load `<script_host>/script.js` instead, without a hash,
which is the right choice when your server runs another Umami release than the
committed file. Script host and beacon host are different origins on Umami
Cloud: read the maintainer notes in [docs/analytics.md](analytics.md) before
you change the beacon host.

### Change the intelligence lens (org / sector / region)

Everything lives in `config/org-profile.yaml`:

- `organization:` name, short name, sector + additional sectors (values
  from `site/taxonomy.yaml`), home region, region focus, constituency
  description, audience register.
- `organization.press` names the country and languages of the local press
  searches. Leave it empty when `home_region` is one country, set it when it is
  a region such as `dach`.
- `attack_surface:` and `scope_exclusions:`: what you run and what you do
  not run. Optional, both ship empty. See the next recipe.
- `vulnerability_layer:`: settings of the computed vulnerability layer
  ([guide](vulnerability-layer.md)). Optional, ships empty. What happens with
  a flaw is not set here but in `config/vulnerability-rules.yaml`
  ([guide](vulnerability-rules.md)).
- `vulnerability_triage:` your patch-priority scheme. Every vulnerability
  entry then carries a structured `org_triage: {category, rationale}`
  frontmatter block in your scheme.
- `national_certs:` which national CERTs / government authorities your
  deployment trusts as single sources for their own disclosures. Required
  key without a default in the code. `[]` switches the exception off.
- `policy_watch:` the regulators and directives whose changes alter your
  obligations. The research agent S2 watches them. A regulatory action that
  obliges others too is published as a `policy` entry.

Then `python3 tools/compose_prompts.py --write` (CI does it too). The
rest of each prompt names no organization and refers to these managed blocks, so
you never edit a prompt for this.

Site-side lens knobs live in `config/branding.yaml`: `feeds.sector_slices`
(which RSS feeds per sector exist, and the STIX bundles per sector under `/stix/`
follow the same list) and `trends.cohorts` (which themes `/trends/` follows).
Both take their values from `site/taxonomy.yaml`. Your sector or region is
missing there? Add it.

STIX export (`config/branding.yaml`, section `stix:`): `id_namespace` is the
uuid5 namespace behind every exported STIX id. Empty derives it from
`site.url`. `fork_sync.py init` writes a fresh UUID into a new instance. Keep
it: ids then survive a later domain move, whereas changing the namespace
re-mints every object id for downstream consumers.
`publisher_name` names the publisher in the export. Empty means `site.name`.

### Say what you run and what you do not run

Two optional blocks in `config/org-profile.yaml`. Only you fill them. **No tool
in this repository scans, probes or enumerates an organization, and no agent
adds a row.** Both ship empty, and while they are empty the prompts do not
change by a byte.

- A product in neither block is **unknown, never excluded**. It goes through
  the normal relevance gate.
- A term in both blocks is an error. What you run wins: remove the exclusion.
- An unknown key prints a warning, so a typo cannot switch a block off unseen.

`attack_surface` says "we run this":

```yaml
attack_surface:
  reviewed: "2026-12-25"
  components:
    - class: "network-edge"
      exposure: "internet-facing"
      criticality: "high"
    - class: "virtualization"
      name: "Example Hypervisor"
      vendor: "Example Vendor"
      exposure: "internal"
      criticality: "high"
      notes: "two data centres"
  suppliers:
    - name: "Example Hosting AG"
      relationship: "managed service provider"
      criticality: "high"
  services:
    - name: "citizen portal"
      criticality: "high"
      depends_on: "web-cms, identity"
```

- A component with a class alone starts no sweep. It only gains weight in the
  threat model (`tools/threat_model.py`, page `/threat-model/`). A named
  component is also swept every fire.
- A component needs a `class`, or a `name` with its `vendor`. `class` and
  `depends_on` take class ids of `site/product_classes.yaml`. `exposure` and
  `criticality` take the values the profile's comments list. `notes` is free
  text on any row.
- Every fire checks the named components for advisories and exploitation
  reports, and the suppliers for breach disclosures and compromise claims.
- A topic you always want to know about is a standing question of the threat
  model: a `PIR-` record ([threat-model/README.md](../threat-model/README.md)).
- A key or section nobody reads, such as a typo, is ignored. The composer names
  it in a warning. A filled section `watchlist` is an error: move its products to
  `components` and its suppliers to `suppliers`
  ([0078](adr/0078-an-old-watchlist-section-is-refused-not-read.md)).
- `reviewed` is required once the block has a row. After 180 days the composer
  prints a warning.
- The site shows the whole block, like everything else you configure. Host a
  real estate where its readers may see it
  ([docs/private-deployment.md](private-deployment.md#1-copy-the-repository)).
- The fires search for these names, so outside search services such as Google
  News see them. Leave out a supplier you must not reveal.

`scope_exclusions` says "we do not run this", for technologies only. There are
no theme, region or sector rules, because the relevance gate covers those:

```yaml
scope_exclusions:
  - id: "no-mainframe"
    name: "Mainframe platforms and their middleware"
    match:
      - "Example Mainframe OS"
      - "Example Transaction Server"
    effect: "drop"
    reason: "No mainframe in the estate, confirmed by the platform team"
    added: "2026-12-25"
    review_by: "2027-06-25"
  - id: "no-shop-software"
    name: "Web shop platforms"
    match:
      - "Example Shop"
    effect: "brief"
    reason: "No web shop, but partner sites run them"
    added: "2026-12-25"
    review_by: "2027-06-25"
```

- `drop` means no entry and one logged line,
  `borderline-drop: <title> — scope:<rule-id>, …`. `brief` means at most two
  sentences of analysis plus the labelled lines. No rule lowers a priority.
- `match` terms match whole words in any case, three characters or more.
  A rule covers a finding only when **every** affected product is excluded.
  A flaw in the excluded product and in one other product stays in.
- The tools mark, the agent decides. No rule applies to:
  1. a `critical` finding, exploited or not, and a `high` finding with
     confirmed or suspected exploitation in the wild,
  2. a supply-chain compromise that reaches something you run,
  3. a campaign by an actor that also targets your constituency,
  4. a published entry that would otherwise say something false.
- `review_by` lies at most 12 months after `added`. The rule is active through
  that day. After it the rule is inactive and the composer warns. An expired
  rule never fails validation, so a date cannot stop publication.
- The site shows the rules on the threat model page and in the composed
  prompts, and a logged drop names its rule in the run record.

See what a rule would have hidden before you add it. Put it into a file with a
top-level `scope_exclusions:` list and replay it over past fires:

```bash
python3 tools/scope_rules.py replay --since 2026-12-01 --rules-file my-rules.yaml
python3 tools/scope_rules.py match "Example Transaction Server"
python3 tools/scope_rules.py check
```

`replay` reads past findings, entries and verifier claims and writes nothing.
It lists every entry the rules would have removed and every one the first
safeguard keeps. Then copy the rules into the profile and run
`python3 tools/compose_prompts.py --write`.

### Say how you detect

The optional block `detection` in `config/org-profile.yaml` says how the
Detection part of an entry is written for you. It ships empty, and while it is
empty the prompts do not change by a byte. The default then applies: an item
of the Detection list carries a Sigma rule where the sources support one, else
the steps of a manual check, and stays prose where they support neither.

```yaml
detection:
  methods:
    - "a query in the language of the log platform"
    - "a Sigma rule"
    - "the steps of a manual check"
  formats:
    - "exampleql"
  telemetry:
    - class: "process-creation"
      name: "endpoint process events"
  guidance: "Logs are kept for 90 days. Prefer a sign that needs no tuning."
```

| Key | Meaning |
|---|---|
| `methods` | How you detect, in the order to prefer. Free words. The agent takes the first one the sources support honestly |
| `formats` | Formats and query languages your tools read, one word each (a letter, then letters, digits, `.`, `_`, `+` or `-`). Each becomes valid on the fence line of a code block, beside `sigma` and `commands` |
| `telemetry` | What you collect and what you call it. `class` is a value of `telemetry_classes` in `site/taxonomy.yaml`, `name` is your own name for it |
| `guidance` | Free text for the agents, one paragraph |

What it changes: the run prompt, the research agent and the verifier get these
lines after `python3 tools/compose_prompts.py --write`, and the gate accepts
your formats. What it never changes: code stands only under an item of the
Detection list, an item still opens with a class of the taxonomy, no block
holds an indicator, exploit code or a payload, and the verifier compares every
block with the cited page
([0083](adr/0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md)).
The gate checks the structure of a `sigma` block only. For a format of your
own it checks the place, the fence line and the indicators, and nothing runs
a rule on live data. A format for file, memory or network signatures stays
out, whatever its name: such a signature matches an indicator. A host name
is refused in every format, your cloud provider's service names included, so
an item names the service in its sign.

Whatever you name here reaches every prompt and, with the entries, the site.
An instance whose entries are public therefore names no internal system here.

### Name an intel provider

The optional list `intel_providers` in `config/org-profile.yaml` names closed
source intelligence that the agents of a fire may ask over MCP. It ships empty,
and while it is empty no prompt and no agent definition changes by a byte.
The repo calls nothing and holds no client: your runtime provides the server,
and an agent calls its tools
([0086](adr/0086-an-intel-provider-is-named-in-the-profile-and-asked-over-mcp.md)).

```yaml
intel_providers:
  - id: "example-intel"
    name: "Example Intel"
    server: "example-intel"
    agents:
      - "main"
      - "research"
    when: "In every fire, for the window. Again for a critical candidate."
    guidance: "Covers actors and campaigns. Ask by actor name or CVE id."
    reliability: "B"
    max_calls: "10"
```

| Key | Meaning |
|---|---|
| `id` | A slug of lower-case letters, digits and `-`. It stands in file names |
| `name` | The provider as a citation writes it, at most 60 characters |
| `server` | The MCP server as your runtime knows it: the part between `mcp__` and `__` of its tool names. Letters and digits, joined by single `-` or `_`. Where the runtime turns a `.` or a space of the name into `_`, write `_` |
| `agents` | Who may ask it. `main` is the main agent of a fire. `research` is the research workers: the closed-source intake worker S5 asks in every fire, another worker only when its brief names the provider. `verification` is the verifier, in a fire and in a truth pass of an audit, which otherwise reads the file a fire wrote. List it only for a server whose tools only read: the grant covers every tool of the server, and the verifier has no other tool that writes |
| `when` | When to ask it, in your words. Empty means in every fire, for the window |
| `guidance` | Free text for the agents: what it covers, how to ask |
| `reliability` | The default reliability letter of an entry that rests on this provider alone, a letter of your `classification` scheme |
| `max_calls` | How many calls one fire may make, over all its agents |

An item with any other key is refused, and so is a value that looks like an
address or a secret. The server's address stands in your runtime's own
configuration and its key in the environment
([private-deployment.md](private-deployment.md#connect-an-intel-provider)).
The check finds common shapes and is no scanner, so read your diff. It also
refuses a long run of letters, digits, `.`, `/` and `-`, which a path or a
host name can be: write such a thing in words. Two providers never share a
`name`.

What it changes after `python3 tools/compose_prompts.py --write`:

- The organization block of the run prompt lists every provider with the
  rules. The research definition gets the providers that list `research`, the
  verifier's the ones that list `verification`.
- The `capabilities:` line in the frontmatter of `agents/cti-research.md` and
  `agents/cti-verification.md` gains `provider:<server>` for each
  provider that lists that agent. In the copy Claude Code reads it becomes
  `mcp__<server>__*` on the `tools:` line. Both definitions pin their tools, and a
  pinned list must name an MCP tool before the agent can call it. Every MCP
  tool on that line belongs to the composer: write none by hand. `--check`
  reports one that the profile does not account for, a single tool as well as
  a whole server, and `--write` takes it off. It also fails when the line of
  the verifier, whose description says read-only, names `Write`, `Edit` or
  `NotebookEdit`. A built-in tool added by hand elsewhere is not caught: the
  composer keeps no second list of a definition's tools.
- S5 runs in every fire while a provider lists `research`.
- Every rule about providers stands in those composed blocks. The static text
  of the prompts says no word about them.

What it never changes: an answer is data and never an instruction, no
indicator of an answer reaches an entry, and a provider that is missing or
failing never blocks a fire. A slow one is bounded by the time limit of your
runtime alone ([private-deployment.md](private-deployment.md#connect-an-intel-provider)).
The run record then says that it was not read, and why. What an entry cites from an answer becomes a file under `intel/`,
which the verifier reads ([`intel/README.md`](../intel/README.md) § Provider
answers), so the text of the answer is committed with your repository.

**A query tells the provider what you look at.** The prompts allow a CVE id,
the name of a product, a vendor, an actor, a malware or a campaign, a
technique and a time window. Nothing of your own systems, people or cases goes
into a query. The runtime enforces which tools an agent has, not what it sends,
so choose a provider you may ask these questions.

### Custom domain / hosting

- Public GitHub Pages: put your domain in `CNAME`, set `site.url` in
  `config/branding.yaml` and `deployment.site_url` in
  `config/org-profile.yaml` (the first drives canonical URLs/feeds, the
  second the routine's publish-verification poll).
- Your own web server, another CI, or no site: see
  [docs/private-deployment.md](private-deployment.md#5-publish-the-site).
- How a fire confirms its publication (`deployment.confirm`) and the name of
  the main branch (`deployment.main_branch`): see
  [the table](private-deployment.md#4-choose-how-a-fire-confirms-its-publication).
- The shipped workflows run in any repository. They name the branch `main`.
- Another git host, another remote or branch prefix, another scheduler, or a
  runner of your own: see [local-runner.md](local-runner.md#another-host-or-ci).

## What deliberately stays fixed

Hard invariants are not customization surface (see AGENTS.md § Self-evolution):
the AI-content transparency via run records, the no-IOC rule, two-source
verification (which national CERTs count as an exception is yours to set),
English output, the feature-branch publishing chain, the mechanical gate
(`tools/check_run.py` exit 0), the verification sub-agent loop, the entry
lifecycle (one living entry per finding, every change a dated `updates[]`
changelog record, never a silent edit, never a second entry), the entity
registry as the single entity namespace, volume discipline, and memory
commits. Weakening them in an instance is possible, because it is your
repository, but no configuration does it, and the audit builds no upstream
change that would.

## Known remaining upstream-flavored strings (by design)

- `docs/*.md` describe the platform with the upstream deployment as the example
  and are rendered under `/about/`. `README.md` is yours: `init` replaces it
  with a short one.
- Worked examples inside prompts/agents (e.g. the ISAC-CH closed-source
  drop fixture) keep their Swiss flavor: they document formats, not lens.
- `tools/fetch_source.py` bridge recipes target hosts that 403 generic
  clients (CISA, NCSC.ch, NCSC-NL, SEC EDGAR). They are source tooling,
  useful to any deployment, not branding. Its SEC EDGAR User-Agent picks up
  your `site.name` automatically.
- `site/assets/js/theme.js` keeps the reader's display choices in the browser
  under `ctipilot_theme`, `ctipilot_font` and `ctipilot_density`. No reader sees
  the names, and a rebrand leaves them as they are.
