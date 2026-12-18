# Browser coverage

The ten main cases assert saved business outcomes after meaningful UI actions.
The five guide cases teach the same authoring and cleanup patterns. All write
cases generate their own record names and delete those records on success.

| Main case | Outcome | Existing native coverage and added check |
| --- | --- | --- |
| TC-01 | Create, reload and delete a lead | Overlaps native lead creation; asserts reloaded name/description. |
| TC-02 | Convert a lead into linked contact/account records | Adds copied phone, persisted relationship and source converted-state checks beyond lead creation. |
| TC-03 | Update lead phone, description and status | Extends generic edit coverage with saved stock lead fields. |
| TC-04 | Cancel lead edits, then save a control edit | Verifies cancellation preserves values while the form can still save. |
| TC-05 | Follow contact/account links in both directions | Adds saved relationship navigation and the reciprocal contact subpanel. |
| TC-06 | Complete an account-linked task | Adds status transition and retained relationship beyond opening Tasks. |
| TC-07 | Resolve and reopen a case | Extends native case creation with lifecycle and retained resolution checks. |
| TC-08 | Win an opportunity | Extends creation with automatic probability change and saved account link. |
| TC-09 | Save a contact note and follow its link | Adds persisted content and relationship navigation beyond opening Notes. |
| TC-10 | Copy billing address to shipping | Native creation already uses the checkbox; checks all five shipping fields after reload. |

Comparisons are based on the checked-out native tests, including
[Leads](../acceptance/modules/Leads/LeadsCest.php),
[Accounts](../acceptance/modules/Accounts/AccountsCest.php),
[Cases](../acceptance/modules/Cases/CasesCest.php) and
[Opportunities](../acceptance/modules/Opportunities/OpportunitiesCest.php).
They do not establish absence of related coverage at other test layers or a
measured coverage-percentage increase.

## Selecting cases

| Label | Selected scope |
| --- | --- |
| `suitecrm-phase4` | All fifteen cases; existing full-suite label used by the CI runner. |
| `suitecrm-main` | Ten main cases. |
| `suitecrm-guide` | Five [guide examples](test-cases/guides/README.md). |
| A case's unique label | One focused case; read its YAML `labels` field. |

Use the recursive `test-cases/**/*.yaml` glob and every rule in `rules/*.txt`.
Multiple CLI labels select a union, not an intersection; choose one scope per run.
The CI runner always expects the complete fifteen-case scope. Focused CLI runs
are useful for debugging and do not substitute for full-suite verification.
