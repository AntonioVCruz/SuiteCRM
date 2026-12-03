# Expanded phase 4 scope

The 2026-12-02 scope targets ten useful main cases and up to five additional
guide flows. Value takes priority over reaching ten: unsupported or redundant
scenarios may be removed with a recorded reason. The reliability target is
**three consecutive clean full runs**, with automatic retries disabled and the
application, cases, rules, variables, settings and environment held fixed.
Any correction or infrastructure interruption restarts that streak. A filtered
development pass does not count as a full-suite pass.

## Main cases

| ID | Outcome verified | Value and native coverage overlap |
| --- | --- | --- |
| TC-01 | Create, reload and delete a lead | Existing connectivity/persistence baseline; intentionally overlaps `LeadsCest.php` creation. |
| TC-02 | Convert lead into linked contact/account, copied phone and converted status | Cross-module conversion; the inspected lead acceptance case creates/deletes a lead without conversion. |
| TC-03 | Save changed lead phone, description and In Process status | Verifies stock lead follow-up after reload; generic generated-module edit tests also exist. |
| TC-04 | Cancel lead changes, then successfully save a control edit | Proves cancellation preserves saved data and that the form can still save. |
| TC-05 | Follow contact/account relationship in both directions | Checks persisted relationship and reciprocal account subpanel; contact creation overlaps native CRUD. |
| TC-06 | Complete an account-linked follow-up task | Checks status transition and retained account relationship; inspected `TasksCest.php` only opens the module. |
| TC-07 | Close and reopen a support case with its resolution retained | Extends native case creation into the support lifecycle and retained relationship. |
| TC-08 | Close an opportunity as won and automatically update probability | Extends native opportunity creation with a business rule and saved relationship. |
| TC-09 | Save contact note content and follow its contact link | Verifies a note's saved content and relationship beyond opening the module. |
| TC-10 | Copy billing fields into shipping and reload saved values | Native account creation also enables copying; this adds explicit reloaded assertions for all five shipping fields. |

These are comparisons with the named acceptance cases/helpers in this checkout,
not claims that no other test layer covers any part of these behaviors.

## Additional guide flows

The five files in `test-cases/guides/` are runnable teaching examples. Their
overlap with native acceptance coverage is intentional and does not increase the
count of main cases.

| ID | Example | Pattern demonstrated |
| --- | --- | --- |
| GUIDE-01 | Customer account creation, edit and deletion | Nested rules, unique data, save/reload assertions and cleanup. |
| GUIDE-02 | Contact creation, edit and deletion | Visible field descriptors and saved job title/department. |
| GUIDE-03 | Required lead last name | Negative validation plus a successful control on the same form. |
| GUIDE-04 | Product catalog maintenance | Currency fields, saved price change and cleanup. |
| GUIDE-05 | Invalid login, successful login, logout and login again | Runtime credentials, negative authentication and session lifecycle. |

## Selecting cases

Every case has `suitecrm-phase4`. Main cases also have `suitecrm-main`, and
examples have `suitecrm-guide`. A unique case label supports focused debugging.
Use recursive `tests/E2E/test-cases/**/*.yaml` with all rules from
`tests/E2E/rules/*.txt`. Select only one label scope per run; multiple CLI labels
are a union. Never overlap runs on the designated suite.

All write cases generate their own record names and delete only those records.
On failure, inspect screenshots and identify the generated records before
cleanup. Do not reset the environment to hide failed-run residue.

## Verification status

The final expanded scope passed **three consecutive full cloud browser runs**
on 2026-12-02: ten main cases plus five guide examples in every run. All 45 case
executions passed. Each CLI exited 0, JUnit reported no failures/errors/skips,
and server case results confirmed all fifteen passed. Automatic retries were
disabled per the user's earlier confirmation. No filtered development run counts
toward this streak.

| Run | Cloud run | Cases | Failures | Errors | Skips |
| --- | --- | --- | --- | --- | --- |
| 1 | [7MMgma5gf2tHGgS63](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/7MMgma5gf2tHGgS63) | 15 | 0 | 0 | 0 |
| 2 | [owL8wYL6ENMyPs9XH](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/owL8wYL6ENMyPs9XH) | 15 | 0 | 0 | 0 |
| 3 | [ijyNnm8GWjYpgRP6p](https://app.testrigor.com/test-suites/ww79PvWATbKwQkQtx/runs/ijyNnm8GWjYpgRP6p) | 15 | 0 | 0 | 0 |

Application source: `d3c0bc80dea550721e598833b9f4498d926e22ed`. The same container/image, test and rule file
hashes, runtime-variable fingerprint and exposed suite profile were retained
across the three runs. Each run ended with zero active leads, contacts, accounts,
tasks, cases, opportunities, notes and products in the isolated environment.
Suite-owned saved cases, rules and global variables remain zero; execution used local
files without saved-suite or settings changes.

Environment: PHP `8.2.36`, MariaDB `10.11.20-MariaDB-ubu2204`, CLI 3.0.0, one Chrome browser node,
`http://localhost:8097` through the CLI tunnel with dual loopback bindings.
Private evidence retains the source/harness manifests, case/rule snapshots,
JUnit, CLI exits, server summaries and cleanup counts. Documentation status was
updated after the streak; executable files remained at the tested hashes.

The earlier development failures were test descriptor issues: Recently Viewed
links collided with autocomplete suggestions; account Contacts panels needed
expansion; Tasks places the related-record input below its module dropdown;
the address-copy checkbox lacks an associated label; and Products requires
scrolling inside All. The optional case Description rich-text input was removed
because the lifecycle assertions use state, status and resolution. These are
test corrections; no application defect or fix is claimed.

This evidence covers the current source-built development instance. The expanded
fifteen-case scope has not been run on the separate release-tag environment.
GitHub-hosted CI has now passed all 15 cases; see [PHASE5.md](PHASE5.md). Full suite settings are not exposed by MCP and their complete
comparison remains pending. Historical two-case five-pass and release evidence
is preserved in README.md and applies only to that scope.


## Subsequent phase 6 verification

The fifteen-case scope subsequently passed final verification on both current upstream default-source and v7.15.2 source-tag deployments. See [PHASE6.md](PHASE6.md) for exact runs, separate investigation results, packaging and remaining limits. Earlier pending-release statements above describe their historical checkpoints; full settings comparison remains pending.
