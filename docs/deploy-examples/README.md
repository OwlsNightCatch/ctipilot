# Deploy examples

Examples, not part of the platform. No workflow here runs, and no gate tests them. Copy one, adapt it and own the copy.

| File | For |
|---|---|
| [static-host.yml](static-host.yml) | GitHub holds the repository, another web server shows the site |
| [gitlab-ci.yml](gitlab-ci.yml) | Another CI merges the fire branches, publishes the site, runs the two watches and starts a fire (GitLab syntax) |

The site shows everything an instance configures, its attack surface included. Serve it only to the readers who may see it ([why](../private-deployment.md#1-copy-the-repository)).

Each job in these files is one command, the same on every host. The file only maps its host's variables to the `CTIPILOT_*` names. Every setting, each command's exit codes and the rights each job needs stand in [docs/local-runner.md](../local-runner.md#another-host-or-ci).

| Job | Command |
|---|---|
| Merge one fire branch into the main branch | `python3 tools/ci.py merge --sha "$SHA" -- "$BRANCH"` |
| Build the site into a directory | `python3 tools/ci.py site --out <directory>` |
| Read the CVE sources between two fires | `python3 tools/ci.py cve-watch` |
| Fail when no intel fire has run for too long | `python3 tools/ci.py fire-watch` |
| A fire on a runner of your own | `tools/fire.sh <claude\|opencode> <cti-run\|quality-audit>`. It depends on the launcher, see [docs/local-runner.md](../local-runner.md#the-launcher) |

What every setup needs:

1. **Something that merges the fire branches (`claude/**` unless you set another prefix) into the main branch.** Fires push fire branches only. On GitHub that is `.github/workflows/auto-merge-claude.yml`, which works in a private repository too. Elsewhere it is the merge command above, started on every push of such a branch. A host without any pipeline lets the launcher merge after the session (`deployment.publish: merge`).
2. **Something that builds the site**, if you want one: the site command above writes a static bundle into the directory. It needs Python 3 and nothing else, and no token.
3. **The matching `deployment` settings** in `config/org-profile.yaml`, see [docs/private-deployment.md](../private-deployment.md#4-choose-how-a-fire-confirms-its-publication) and [the table of every key](../local-runner.md#settings-of-deployment).
4. **A token for each job that pushes**, as a masked secret of your CI, handed over to the commands as `CTIPILOT_GIT_TOKEN`. They never write it to a file and take no address that carries one.

Nobody has run these files. The commands in them were tested against local repositories only ([what is not proven](../local-runner.md#not-proven)).

A web server that pulls and builds on a timer needs no CI at all. That variant stands in [docs/private-deployment.md](../private-deployment.md#pull-and-build-on-the-web-server).
