# Verification evidence

## Current runner checks

The CI runner at revision `e5013de0306e59ab1fe1c17c66b77bf4580a4372` passed
23 offline unittest methods on Windows/Python 3.13.3 and Ubuntu 24.04/Python 3.12.3
on 2026-12-03. Actionlint 1.7.12 passed. These tests cover status/source guards,
fresh reports, JUnit validation, CLI exit handling and secret redaction. Run them
with the [documented command](README.md#offline-runner-tests).

The changed runner and workflow passed hosted validation on 2026-12-03 at
`999cd1019aa1e5e20e188f816a949b4859d41d0f`: all three jobs succeeded, including
23 offline tests and fifteen browser cases. Source/harness hashes and the
application installation probe matched that revision; CLI exit was 0 and the
fresh JUnit report contained zero failures, errors or skips. Evidence upload
and disposable-environment shutdown succeeded. Saved case/rule content, labels,
variable/dataset metadata and the exposed suite profile matched before/after.

Attempt 1 failed before browser execution because the locked Composer archive
download returned HTTP 429 from codeload.github.com. Attempt 2 passed at the
same revision without configuration changes. Both attempts are retained; only
one browser execution occurred. This is one hosted pass, separate from the
historical three-run streak, and does not establish a new reliability streak.

## Current conformity checks and remaining verification

On 2026-12-03 the three PHP harness files gained the documented SuiteCRM license
header. PHP_CodeSniffer 4.0.4 passed the repository PSR-2 ruleset, with narrow
documented exceptions for the required `sugarEntry` bootstrap constant and its
side effects. PHP syntax checks passed; executable tokens matched before/after.
These are local checks, not a browser run of the updated files.

The final harness has no new three-run reliability streak or final default/release
run. The application revisions below were still current when rechecked on
2026-12-03, and all fifteen case files and fourteen rules remained byte-identical.
Historical results apply to their recorded harness inputs; the hosted pass above
verifies `999cd1019`, before the license/comment changes. Complete suite-settings
comparison remains pending.

## Recorded browser runs

Dates are UTC. Every listed full run executed ten main cases and five guides,
with CLI exit 0, zero JUnit failures/errors/skips and one passed flow per case.

| Verification | Date | Tested revision | Evidence |
| --- | --- | --- | --- |
| Three consecutive full cloud runs: 45 case executions | 2026-12-02 | Application `d3c0bc80dea550721e598833b9f4498d926e22ed`; fixed case/rule/environment profile | [Run 1](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/7MMgma5gf2tHGgS63), [Run 2](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/owL8wYL6ENMyPs9XH), [Run 3](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/ijyNnm8GWjYpgRP6p) |
| Manual hosted CI using the configured fork credential | 2026-12-02 | Checked-out source/harness `36f91b3fc4d6774525378115cdd67f106df083df` | [Actions](https://github.com/AntonioVCruz/SuiteCRM/actions/runs/46931310430), [browser run](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/uaRjuskwhg8baudqL) |
| Changed CI: hosted attempt 2, fifteen cases | 2026-12-03 | Source/harness `999cd1019aa1e5e20e188f816a949b4859d41d0f` | [Actions attempt 2](https://github.com/AntonioVCruz/SuiteCRM/actions/runs/47149200270/attempts/2), [browser run](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/vuQZoDJzCNkqwxwhC) |
| Final default-source verification: fifteen cases | 2026-12-03 | Application `d3c0bc80dea550721e598833b9f4498d926e22ed` | [Browser run](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/kHhPcNBGm8jywoDcG) |
| Release source-tag verification: fifteen cases | 2026-12-03 | `v7.15.2`, application `d6bca97a0159ec019a969b86eca32affab3beb7c` | [Browser run](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/YNhbhZurP3BAG6vC6) |

The final default/release runs used identical harness file hashes and ended with
zero active records in all eight test entity tables. Saved case/rule identities,
step hashes, labels, variable/dataset metadata and exposed suite profile matched
before/after. The hosted checkout's application files matched the default source
above; its additional files supplied the harness. Local runs recorded application
revisions and harness file hashes separately.

## Scope and limits

The recorded profile used PHP 8.2.36, MariaDB 10.11.20, CLI 3.0.0, a single cloud
Chrome node and localhost tunneling with both loopback bindings. Automatic retries
were disabled according to the suite operator's confirmation. A complete suite
settings export/comparison was unavailable; no settings file was supplied.

The release check built the source tag, not a vendor binary package. Its single
pass is separate from the three-run development-profile streak. The browser cases
use an administrator and fixed application preferences; other roles, browser
matrices and custom configurations remain outside this evidence. Run artifacts
follow repository/service retention, so retain redacted reports and file manifests
when recording new verification.
