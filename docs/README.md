# Documentation

What this project is, in two minutes: the [README](../README.md). This page lists everything else.

## Start here

| Read | It answers |
|---|---|
| [Goals](goals.md) | What is this for, for whom, and what will it not do? |
| [Architecture](architecture.md) | How does it work from end to end? Read down to "The publish chain" for the overview |
| [Customization](customization.md) | What can an organization set: region, sector, products, rules, name and look? |
| [Operating](operating.md) | How do I set it up, change it, watch it and repair it? |

## Deep dives

### Understand how it works

| Read | It answers |
|---|---|
| [Architecture](architecture.md), from "Every directory" on | Which file is written by whom, and read by whom? |
| [The data model](pipeline.md) | Which fields and rules hold for a finding, a name and the record of a run? What does the gate check? This one is normative: when another text disagrees, it wins |
| [Routines](routines.md) | Which agents and prompts are there, and what starts them? |
| [New vulnerabilities](vulnerability-layer.md) | How does a public flaw record become a row, a lead or a finding, and what is missed? |
| [How to match](matching.md) | Which file does a tool read to match an inventory against the site, what does each field promise, and what does a missing value mean? |
| [Reader analytics](analytics.md) | What does the site count about its readers, and what not? |
| [The site](../site/README.md) | How are the pages, feeds and data files built? |

### Run it

| Read | It answers |
|---|---|
| [Waiting for the operator](operator-patches.md) | What can only a person do, such as a change of a workflow? |
| [Operating](operating.md#when-something-goes-wrong), the last part | What do I check first when something breaks? |

### Fit it to an organization

| Read | It answers |
|---|---|
| [Run your own instance](private-deployment.md) | How do I make a copy, keep it private and take later improvements? |
| [Vulnerability rules](vulnerability-rules.md) | Which flaws get a finding, which wait for a look, and how do I change that? |
| [Threat model](../threat-model/README.md) | How do I tell the runs what my organization wants to know and expects? |
| [Closed-source documents](../intel/README.md) | How do I hand a document to the next run? |
| [Branding](../site/branding/README.md) | Where do my logo, fonts and CSS go? |
| [Local runner, another host, another CI](local-runner.md) | How do I run a fire on my own hardware, keep the repository on another git host or start the steps from another scheduler? |
| [Deploy examples](deploy-examples/README.md) | Which pipeline files can I copy for another host or another CI? |

### Check its security

| Read | It answers |
|---|---|
| [Security](security.md) | Who can publish, what can text from outside reach, and which risks are open? |
| [Report a vulnerability](../SECURITY.md) | How do I report one in private? |

### Find out why a rule exists

| Read | It answers |
|---|---|
| [Decision records](adr/README.md) | What was decided, why, and what was rejected? |
| [Changes of the instructions](../prompts/CHANGELOG.md) | What changed in which version? |

## Folders

| Folder | Holds |
|---|---|
| [`adr/`](adr/README.md) | One record for each decision that shapes the platform |
| [`audits/`](audits/) | The dated reports of the audits and platform reviews |
| [`measurements/`](measurements/) | What was measured when the platform was changed, mostly cost and the work of the verifier |
| [`deploy-examples/`](deploy-examples/README.md) | Two example pipeline files for another host or CI. Copy one, nothing here runs |
