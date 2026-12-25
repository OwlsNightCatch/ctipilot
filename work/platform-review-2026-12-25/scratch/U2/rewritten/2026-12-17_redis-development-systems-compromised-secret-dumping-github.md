title: Redis development systems compromised: secret-dumping GitHub Actions workflows pushed to nine public repositories, package-signing keys replaced
headline: Redis breach: no Redis software was modified, but remove the old packages.redis.io key before your next install
summary: An attacker used compromised GitHub tokens on 2026-12-14 to add malicious workflows to Redis repositories. Redis found no software modified, but it replaced its signing keys: swap the key before the next install or update from packages.redis.io.
action: Before the next Redis install or update from packages.redis.io, remove the old signing key, configure Redis's replacement and keep signature verification on. No rollback, pinning or reinstall is needed.
sourcing_note: The release review is Redis's own. Redis does not say how the tokens were obtained.

The attacker pushed secret-dumping workflows to nine public repositories ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)) and to internal ones, where they ran and exposed a limited number of credentials. Redis's review, completed 2026-12-17, found that no Redis software was modified, replaced or published. New releases are paused while build systems are restored ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). One targeted repository had a build environment with no branch rule and no reviewers, and its release job imported the key that signs the APT indexes ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Exposure:** hosts that install or update Redis from packages.redis.io through APT or RPM. The attacker also retrieved backup data of 26 entry-level databases bought through third-party services, whose owners Redis contacted ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)).

**Detection:** in your own GitHub estate, audit-log and workflow-run records. Deleted runs show as gaps in run numbering when you list runs per workflow, and GitHub Enterprise Cloud keeps Git events for seven days ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Defender takeaway:** check that no secret that signs or publishes sits in an environment without a branch limit or an independent reviewer ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

## Update — 2026-12-18T04:42:22Z

Redis's release review found that the attacker did not modify, replace or publish any Redis software, container images and client libraries included. The signing-key swap is the one customer step left, and new releases are paused ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). Aikido and StepSecurity found no public release traceable to the attacker ([Aikido Security, 2026-12-16](https://www.aikido.dev/blog/redis-github-accounts-compromised); [StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).
