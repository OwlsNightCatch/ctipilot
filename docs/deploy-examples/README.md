# Deploy examples

Examples, not part of the platform. No workflow here runs, and no gate tests them. Copy one, adapt it and own the copy.

| File | For |
|---|---|
| [static-host.yml](static-host.yml) | GitHub holds the repository, another web server shows the site |
| [gitlab-ci.yml](gitlab-ci.yml) | Another CI merges the feature branches and publishes the site (GitLab syntax) |

The site shows everything an instance configures, its attack surface included. Serve it only to the readers who may see it ([why](../private-deployment.md#1-copy-the-repository)).

What every setup needs:

1. **Something that merges `claude/**` into the main branch.** Fires push feature branches only. On GitHub that is `.github/workflows/auto-merge-claude.yml`, which works in a private repository too.
2. **Something that builds the site**, if you want one: `python3 site/build.py` writes a static bundle to `site/_site/`. It needs Python 3 and nothing else.
3. **The matching `deployment` settings** in `config/org-profile.yaml`, see [docs/private-deployment.md](../private-deployment.md#4-choose-how-a-fire-confirms-its-publication).

A web server that pulls and builds on a timer needs no CI at all. That variant stands in [docs/private-deployment.md](../private-deployment.md#pull-and-build-on-the-web-server).
