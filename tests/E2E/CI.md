# Opt-in browser CI

The workflow at `.github/workflows/e2e-tests.yml` is manual (`workflow_dispatch`).
It is advisory: no pull-request, push or scheduled trigger is configured, and it
should not be a required merge check. SuiteCRM currently has no other Actions
workflow to extend; its older Travis configuration uses a different runtime.
Manual execution keeps the external dependency and usage under an owner's control.

## Offline runner tests

Run the CI runner's regression tests from the repository root:

```bash
python3 -m unittest discover -s tests/E2E/tests -v
```

The tests use Python's standard library and temporary synthetic fixtures. They
require no Docker, testRigor CLI, credentials or network access. They cover suite
and source guards, CLI exit codes, fresh JUnit reports, execution counts, report
failures and secret redaction. The workflow runs them in a separate job even
when browser credentials are absent; the browser job requires their success.

## Configuration and trust

An owner must explicitly approve hosted execution before configuring:

- Repository secret `TESTRIGOR_CI_TOKEN`: a token authorized for the chosen suite.
- Repository variable `TESTRIGOR_SUITE_ID`: a dedicated SuiteCRM Chrome web suite.

The gate skips the browser job when either value is absent. The workflow never
runs untrusted pull-request code with secrets. Dispatch only reviewed branches;
someone able to modify a dispatched workflow can access its run-step secret.
The job has `contents: read`, checkout does not persist Git credentials, actions
are pinned to full SHAs, and CLI 3.0.0 is installed explicitly.

Use one sequential test node, automatic retries disabled, and the intended Chrome
desktop profile. Review inherited rules, variables, data, baselines and settings
when establishing a suite. Do not infer a complete settings export from repository
files: MCP did not expose all settings during development. No settings file is
sent, since an unverified settings key could silently change server behavior.
Record the approved profile and compare settings before/after the first use.
The tunnel supplies its proxy only for the run. A separate CI suite is preferred
to sharing the development suite; ownership and service terms need agreement.

## Execution and evidence

The job builds the checked-out source with Composer's lockfile, uses the pinned
PHP/Apache and MariaDB images, provisions a disposable instance through the same
installer used locally, and opens a CLI tunnel to `http://localhost:8097`.
Both IPv4 and IPv6 loopback bindings are required. This network path passed on the
Windows development host and GitHub's Ubuntu runner; the full hosted pass is
recorded in [PHASE5.md](PHASE5.md).

The token is mapped to `TESTRIGOR_API_KEY` only for the browser step, never a CLI
argument. Generated application credentials, the CLI home and raw JUnit output
stay under the runner's temporary directory outside checkout. The runner passes
all local cases (including guide examples), all rules, runtime variables, labels
and branch/commit together. The recursive case glob and `suitecrm-phase4` label
select the full expanded scope documented in PHASE4.md.
It omits `--explicit-mutations` and `--settings-path`. In this verified CLI 3.0.0/suite
profile, supplied-file runs left suite-owned saved objects unchanged; this is a
scoped observation, not a guarantee for every server, version or input type. The CLI branch/commit flags used by this workflow isolate its run from the saved baseline. A separately approved authoritative baseline synchronization must omit those flags; record its app/harness revisions in evidence instead. It rejects an active/unknown suite before submitting.

The suite-specific concurrency group has cancellation disabled. GitHub may still
supersede an older pending job when another dispatch is queued; this configuration
does not guarantee execution of every queued request. This serializes
jobs in this repository only: the owner must also coordinate local runs and runs
from other repositories, which GitHub cannot lock. A new testRigor run can cancel
an existing one. Do not manually cancel a running job without checking the remote
run afterward. The job timeout is 45 minutes including image build; after a
timeout, verify the remote run has ended before trying again.

The browser runner preserves the CLI exit code and also rejects missing JUnit,
failures, errors, skips or a case count different from the repository's recursive
YAML case count. Uploaded evidence has a
unique run/attempt name and seven-day retention: redacted JUnit, CLI/installation
and container logs, plus source/harness SHA, file hashes and resolved image ID.
Runtime files and application configuration are excluded. CLI results identify
the remote run; screenshots remain subject to the suite's visibility and retention.
Do not use real customer data. Token rotation and service limits are not configured
or promised by this contribution.

## Ownership and maintenance

For the fork simulation the contributor operates the development suite. No upstream
service account, budget, token holder, rotation interval or triage owner has been
agreed. Before upstream activation, maintainers must accept the service dependency,
visibility/retention and terms, appoint a suite/token owner and failure triager,
and choose a rotation policy. Provision credentials directly into repository
secrets; never commit them or copy a developer's PAT into this harness.

For a failure, first preserve the remote run ID and redacted artifacts, classify
setup/network, test descriptor, application behavior or unknown, and inspect the
failed screenshot. Clean only records demonstrably owned by that failed run.
Changes to cases, rules, variables, settings or environment restart the three-run
reliability count. Updating action SHAs, CLI versions or image digests requires
review and verification; digest pins do not pin Debian package repositories.

To remove the integration, disable/delete this workflow, revoke its service token,
delete the repository secret and suite variable, and have the suite owner archive
or delete the dedicated suite according to agreed retention. Locally, `stop`
preserves data; the documented guarded `reset` destroys only harness-owned volumes.

## Verification status

The original two cases have historical five-run local/cloud browser evidence
listed in README.md. Expanded phase 4 coverage has completed its separate
three-run streak; exact evidence and limits are in PHASE4.md.
The workflow has local actionlint and fixture checks for missing configuration,
active-suite refusal, exit/JUnit handling and secret redaction. These checks start
no cloud runs. Separate final default/release source-tag browser passes are listed
in README.md; these ran from the development host. Hosted CI passed all 15 cases; see PHASE5.md for the run and current activation
state. Full settings comparison remains pending. Hosted evidence is separate
from the historical two-case and expanded three-run reliability evidence.

The workflow is now installed on the fork's hotfix default branch. Manual run
[46931310430](https://github.com/AntonioVCruz/SuiteCRM/actions/runs/46931310430) passed all 15 cases using the owner-configured
repository secret; that secret remains configured. See PHASE5.md for activation
and credential history.
