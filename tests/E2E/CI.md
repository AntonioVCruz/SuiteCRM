# Optional browser CI

The [workflow](../../.github/workflows/e2e-tests.yml) runs by manual dispatch and
is advisory. It provides browser checks for reviewed branches; it does not
automatically test incoming pull requests.

## Configure and dispatch

Configure a dedicated Chrome web suite with one sequential node and retries
disabled. Review inherited data/rules, parsing and execution settings, visibility
and retention. Agree a suite/token owner, rotation policy and failure triager.

| Repository configuration | Value |
| --- | --- |
| Secret `TESTRIGOR_CI_TOKEN` | A CI credential authorized for the selected suite. |
| Variable `TESTRIGOR_SUITE_ID` | The dedicated suite's ID. |

Provision the credential directly into repository secrets. The browser step maps
it to `TESTRIGOR_API_KEY`; credentials are never passed as CLI arguments.
Dispatch **Optional browser E2E** from Actions after reviewing the chosen branch
and confirming no other client is using the suite. A modified workflow can access
its run-step secret, so branch selection is a trust decision.

| Job | Behavior |
| --- | --- |
| `harness-tests` | Runs the [offline regression tests](README.md#offline-runner-tests) on every dispatch, including when credentials are absent; five-minute limit. |
| `gate` | Checks that the secret and suite variable are present. Missing configuration skips browser execution. |
| `e2e` | Requires successful offline tests and configuration; builds/provisions the checked-out source and runs all fifteen cases; 45-minute limit including build. |

The workflow uses read-only repository permission, checkout without persisted
credentials, pinned action SHAs and CLI 3.0.0. It creates a disposable source-built
environment on Ubuntu 24.04, then exposes localhost:8097 through the CLI tunnel.
Both IPv4 and IPv6 loopback bindings are required.

## Reports and data handling

The runner checks suite status and refuses active/unknown runs before submitting.
It supplies all case/rule files, private runtime variables and branch/commit
context. The recursive case count includes guide examples. It omits replacement
and settings-file flags; saved baseline content stayed unchanged in the recorded
CLI 3.0.0 branch runs. Baseline synchronization is a separate administrative task.

A successful job requires CLI exit 0 and a fresh JUnit report with the expected
case count. Missing/malformed reports, inconsistent totals, unsuccessful case
statuses, failures, errors and skips fail the job. A nonzero CLI exit is retained.
See [verification](VERIFICATION.md) for the tested revisions and remaining limits.

Evidence artifacts are named by run/attempt and retained for seven days. They
contain redacted JUnit, CLI/installation/container logs, source/harness metadata,
file hashes and resolved image ID. Private environment files, CLI configuration
and application configuration stay outside the uploaded directory. Screenshots
and run data follow the service's visibility and retention settings. Use synthetic
data and a credential intended for CI rather than a personal developer credential.

## Failures and concurrency

The suite-specific concurrency group has cancellation disabled. GitHub may
supersede pending jobs, and the lock covers this repository only. Coordinate
local clients and other repositories separately: another testRigor submission
can cancel the active run.

For a failure, preserve the run ID and redacted artifacts, inspect the failed
step/screenshot and classify setup, network, test descriptor or application
behavior. Clean only records identified as belonging to that failed run. After
a job cancellation or timeout, verify the remote task ended before retrying.
Cleanup is configured with `always()` to stop the harness containers.

## Maintenance and removal

Run the offline tests when changing the runner. Changes to CLI versions, images,
browser cases, rules or suite settings also need appropriate browser verification;
older run results apply to their recorded inputs. Digest pins do not freeze Debian
repositories or Composer artifact availability.

Before enabling this in another repository, agree service ownership, terms,
visibility/retention, token rotation and triage. To remove it, disable/delete the
workflow, revoke its CI credential, remove the secret/variable and have the suite
owner archive or delete the suite under the agreed retention policy. Locally,
`stop` preserves data; the [guarded reset](README.md#stop-or-reset) removes only
the selected harness project's volumes.
