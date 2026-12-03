# Phase 6 — final verification and contribution package

The unchanged fifteen-case contribution has final verification against the current upstream hotfix source and latest release source tag. Upstream hotfix was rechecked as d3c0bc80dea550721e598833b9f4498d926e22ed and the latest release as v7.15.2 on 2026-12-02 local time (2026-12-03 UTC). These are separate single final-target passes; they do not extend the earlier three-run reliability streak to a different environment.

| Target | Application source | Cloud run | Result |
| --- | --- | --- | --- |
| default | `d3c0bc80dea550721e598833b9f4498d926e22ed` | [kHhPcNBGm8jywoDcG](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/kHhPcNBGm8jywoDcG) | 15 passed |
| release | `d6bca97a0159ec019a969b86eca32affab3beb7c` | [YNhbhZurP3BAG6vC6](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/YNhbhZurP3BAG6vC6) | 15 passed |

Each synchronous CLI 3.0.0 run exited 0, produced fresh JUnit with fifteen cases and zero failures/errors/skips, and reconciled all fifteen expected remote case names with exactly one passed flow each. Both ended with zero active records across the eight test entity tables. Saved case/rule identities and step hashes, case labels, variable/dataset metadata and exposed suite profile were compared before/after and remained unchanged; no settings file or explicit mutations were supplied. Full file hashes, selected names, container/image identity, runtime-variable fingerprints and reports are retained privately.

Both deployments use PHP 8.2.36 and MariaDB 10.11.20, separate volumes/credentials, dual localhost bindings and a single sequential cloud Chrome node through the CLI tunnel. The default-source target is localhost8097; the release target is localhost8107. The release result covers a source-tag build, not a vendor binary package or a release reliability streak. Automatic retries were disabled per the operator's earlier confirmation; a complete settings comparison is unavailable.

## Description-field investigation

The separate Cases Description probe passed. It entered controlled HTML through the rich editor's visible Tools → Source code dialog, verified the rendered content, saved, reloaded and reopened the case, then deleted its generated case and account. This demonstrates persistence on that path; it is not exhaustive coverage of direct WYSIWYG typing. No application defect was reproduced. Separate probe: [t5ZjXRj7s3RkNewgp](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/t5ZjXRj7s3RkNewgp). The probe is private investigation material and is excluded from the fifteen contributed cases and reliability counts. Earlier screenshots showed the rich editor's Edit menu selected with the body blank, and another failed attempt remained on an account detail page. Those observations do not demonstrate persisted text loss.

## Review and remaining dependencies

All twenty-nine case/rule files match the reviewed profile. Local actionlint, nine CI gate/redaction fixtures, Bash syntax and PHP provisioning-helper syntax passed. The known-credential scan passed. Documentation changed after execution; executable case/rule/harness inputs were preserved at their tested hashes.

The fork hotfix branch already contains the opt-in integration and has its own successful hosted verification, recorded in PHASE5.md. A local review branch, proposal, PR description, maintainer question, patch and source archive are prepared. No new issue, PR, push or upstream activation was performed. The contributor's testRigor employment is disclosed in discussion drafts. An upstream feature submission still needs a real accepted proposal, issue-linked commit naming, publication approval and the contributor's CLA before merge. No fictitious issue number is used.

Full settings comparison remains pending by the operator's explicit choice because browser discovery returned no available backend. Exposed metadata equality is not a full settings or historical-profile comparison. Shared/upstream service ownership, visibility/retention, token rotation, triage and terms remain decisions for maintainers. No free-tier or service guarantee is claimed. The owner-configured fork secret is retained and untouched.
