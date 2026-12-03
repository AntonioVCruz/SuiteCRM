# Phase 5 — opt-in hosted CI

Phase 5 began on 2026-12-02 after the first GitHub-hosted browser verification
passed. [GitHub run 46927596411](https://github.com/AntonioVCruz/SuiteCRM/actions/runs/46927596411) built and provisioned the
checked-out source on Ubuntu 24.04 and executed all ten main cases and five guide
examples through the CLI tunnel. [Cloud run Db2igoLTSDZbCa48B](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/Db2igoLTSDZbCa48B)
passed all 15 cases, each with one execution. JUnit had 0 failures, 0 errors and 0
skips, the CLI exited 0, both Actions jobs succeeded, evidence uploaded, and the
disposable environment stopped successfully.

Tested commit: `f256adfa13d7b3c9bc4daa8549d63cbe34853046` on `ci/testrigor-hosted-verification`. The application tracked
files match parent `d3c0bc80dea550721e598833b9f4498d926e22ed`; the commit adds the
reviewed harness. Case and rule hashes match the phase 4 three-pass profile.
This is one hosted pass, separate from the three local/cloud reliability runs.

## Repository decisions

| Decision | Choice and reason |
| --- | --- |
| Trigger | Manual workflow_dispatch, advisory. No push, PR or schedule trigger remains. |
| Hosting proof | GitHub Ubuntu 24.04 builds the pinned source-based Docker harness; cloud Chrome reaches localhost:8097 through the CLI tunnel with dual loopback bindings. |
| Scope | All 15 local cases, including guides; recursive YAML selection and an exact report-count gate. |
| Limits | 45-minute job timeout, one sequential browser node, automatic retries disabled, seven-day evidence retention. |
| Concurrency | Suite-specific GitHub lock, cancellation disabled; coordinate local use of the same suite. |
| Credentials | TESTRIGOR_SUITE_ID and the user-provided TESTRIGOR_CI_TOKEN are configured and verified. The earlier temporary PAT secret was removed before this configuration. |
| Ownership | This fork test was authorized by the fork owner. Permanent service-token ownership, rotation and triage arrangements require agreement before ongoing/upstream activation. |
| Removal | Disable/remove the workflow, revoke its dedicated service token, remove secret/variable, and let the suite owner apply the agreed retention policy. |

## Bootstrap and current activation

The fork initially had no workflow on its default branch. A push trigger limited
to the isolated verification branch bootstrapped this one hosted test. It was
removed after success; the execution job itself is unchanged. The initial test did not change hotfix. The owner later approved default-branch
installation, which is now complete and verified as recorded below. No issue or
PR was created. Missing credentials continue to skip the browser job.

## Evidence and remaining work

Private evidence retains the GitHub run/jobs and logs, downloaded redacted JUnit,
CLI exit, checked-out source and harness hashes, image ID and cloud case results.
The temporary PAT was supplied only through encrypted GitHub secret input; it
was never committed, printed or passed as a command argument. Suite-owned saved
cases, rules and variables remain 0, and no settings file was applied.

The owner has now provided and verified the repository credential. Agree shared
ownership, rotation and triage before expanding beyond owner-operated manual runs. Complete suite-settings comparison remains pending; MCP
exposes only part of the profile, and a pre-hosted full settings snapshot was
not captured. The expanded suite has not been run on the separate release-tag
deployment. These limits do not change the recorded hosted 15-case result.

## Default-branch activation and configured-secret verification

The fork owner subsequently configured TESTRIGOR_CI_TOKEN directly in GitHub and
approved installation on hotfix. The reviewed integration was fast-forwarded to
the default branch at `36f91b3fc4d6774525378115cdd67f106df083df`. A manual workflow_dispatch then passed all 15
cases using the user-provided repository secret: [GitHub run 46931310430](https://github.com/AntonioVCruz/SuiteCRM/actions/runs/46931310430)
and [cloud run uaRjuskwhg8baudqL](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/uaRjuskwhg8baudqL). Both jobs and all required steps
passed, JUnit had zero failures/errors/skips, and the CLI exited 0. Each case
had one execution. Source, image and harness metadata are retained privately.

The secret remains configured. Its value was not retrieved, printed or copied
into source. TESTRIGOR_SUITE_ID remains `ww79PvWATbKwQkQtx`. The earlier temporary PAT
secret had been removed before the owner supplied this new configuration.

The workflow is now installed on hotfix and available under Actions → Optional
browser E2E → Run workflow. It remains manual-only, advisory, and sequential;
there are no push, pull-request or scheduled triggers. Missing configuration
continues to skip the browser job. Suite-owned saved cases/rules/variables remain
zero, and no suite settings file was applied. No upstream, issue or PR action
was performed.

Complete suite-settings comparison and any shared/upstream ownership, rotation
or triage arrangements remain separate follow-up work. The earlier release-tag
verification still covered only the historical two-case scope.


## Authoritative baseline synchronization

The separately authorized baseline synchronization on 2026-12-02 passed all 15 cases in cloud run `5MCGesA8MDnKnx8Qa`, with CLI 3.0.0 exit 0, zero JUnit failures/errors/skips and exactly one passed flow per case. The saved suite was then verified to contain all 15 cases and14rules matching the local contribution; saved variables/datasets remained zero and application cleanup counts were zero. Source under test was `d3c0bc80dea550721e598833b9f4498d926e22ed`; exact harness hashes and image identity are retained privately.

This command omitted CLI branch/commit context, which isolates runs from the saved baseline, while retaining provenance in private evidence. The first branch-isolated attempt `cGmKogY4f8358EoSR` remains a separate 15/15 pass and did not synchronize the root baseline. No settings file was supplied; exposed profile metadata was unchanged, but full settings comparison remains unavailable. These results are separate from hosted CI and release-tag verification. The owner-configured GitHub secret remains configured.


## Subsequent phase 6 verification

The fifteen-case scope subsequently passed final verification on both current upstream default-source and v7.15.2 source-tag deployments. See [PHASE6.md](PHASE6.md) for exact runs, separate investigation results, packaging and remaining limits. Earlier pending-release statements above describe their historical checkpoints; full settings comparison remains pending.
