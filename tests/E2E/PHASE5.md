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
| Credentials | TESTRIGOR_SUITE_ID remains configured. The user-approved temporary project PAT was removed from TESTRIGOR_CI_TOKEN after testing; configure a suite CI token for ongoing use. |
| Ownership | This fork test was authorized by the fork owner. Permanent service-token ownership, rotation and triage arrangements require agreement before ongoing/upstream activation. |
| Removal | Disable/remove the workflow, revoke its dedicated service token, remove secret/variable, and let the suite owner apply the agreed retention policy. |

## Bootstrap and current activation

The fork initially had no workflow on its default branch. A push trigger limited
to the isolated verification branch bootstrapped this one hosted test. It was
removed after success; the execution job itself is unchanged. The fork's hotfix
default branch was not changed, and no issue or PR was created. Manual dispatch
requires workflow installation on the default branch, which remains a separate
publication decision. Missing credentials continue to skip the browser job.

## Evidence and remaining work

Private evidence retains the GitHub run/jobs and logs, downloaded redacted JUnit,
CLI exit, checked-out source and harness hashes, image ID and cloud case results.
The temporary PAT was supplied only through encrypted GitHub secret input; it
was never committed, printed or passed as a command argument. Suite-owned saved
cases, rules and variables remain 0, and no settings file was applied.

Before ongoing activation, provide a dedicated suite CI token and agree ownership,
rotation and triage. Complete suite-settings comparison remains pending; MCP
exposes only part of the profile, and a pre-hosted full settings snapshot was
not captured. The expanded suite has not been run on the separate release-tag
deployment. These limits do not change the recorded hosted 15-case result.
