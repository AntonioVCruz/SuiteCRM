# Optional browser E2E harness

Final fifteen-case default/release verification and contribution packaging are recorded in [PHASE6.md](PHASE6.md). Full settings comparison remains pending by the operator's agreement.

The expanded scope is ten main cases plus five additional guide examples; see
[PHASE4.md](PHASE4.md) for their purpose, coverage overlap and current status.
The expanded suite completed three consecutive unchanged full-suite passes
(45 successful case executions); exact run links and limits are in PHASE4.md. The
five-run evidence below is historical evidence for the original two cases and
does not establish the reliability of the expanded suite. Manual CI is installed on hotfix and has passed all 15 cases using the fork's
configured secret. See [PHASE5.md](PHASE5.md) for evidence and usage.

This harness builds the checked-out SuiteCRM 7 source with its Composer lockfile.
It uses dedicated Docker Compose volumes and exposes the application only on
IPv4 and IPv6 loopback on port 8097. It does not use the public demo or a prebuilt
SuiteCRM release.

Prerequisites: Docker with Compose, Bash, Git, and OpenSSL. On Windows use WSL
with Docker Desktop integration or Git Bash. Shell scripts use LF line endings.

```bash
bash tests/E2E/scripts/install-suitecrm.sh install
bash tests/E2E/scripts/install-suitecrm.sh status
bash tests/E2E/scripts/install-suitecrm.sh restart
```

The first installation generates private credentials in ignored `tests/E2E/.env`.
Set `E2E_ENV_FILE` to keep that file outside the checkout. Subsequent installations
preserve it and the application's data. Never publish the environment file,
application configuration, raw installer output, or testRigor credentials.

`E2E_PROJECT_NAME` defaults to `suitecrm-e2e`; additional isolated profiles must
start with `suitecrm-e2e-`. Select a free port with `E2E_PORT` before creating a
new environment file. No database port is published. Startup waits for database
health and HTTP readiness, then checks the configured database and admin account.
These infrastructure checks do not establish a browser test pass.

The image pins upstream image digests. Debian package repositories and Composer
artifact availability remain external build dependencies. Build logs, the resolved
application image ID, runtime versions, source SHA, and harness file hashes should
be retained privately for each verified environment.

`logs` prints container logs and `stop` preserves both volumes. The guarded reset
removes this Compose project's database and application volumes, including uploaded
files, user records, configuration, and sessions; it preserves the environment
file and therefore reuses its credentials. For a new source revision prefer a new
project/environment profile. Reset only disposable harness-owned instances:

```bash
E2E_CONFIRM_RESET=suitecrm-e2e bash tests/E2E/scripts/install-suitecrm.sh reset
```

The `suitecrm-smoke` case creates one uniquely named lead, reloads it to verify its
saved name and description, then deletes it. `suitecrm-conversion` creates a lead
with an account name and phone, converts it into a contact/account, checks copied
data, the saved account relationship and converted status, and deletes all three
records. Reusable rules log in, navigate to Leads, and delete the current record.
Supply `e2eUsername` and `e2ePassword` from the private environment
at run time; no credentials or target URL belong in test steps. The source-built
environment completes first-run preferences through SuiteCRM's model interfaces.

For the cloud CLI tunnel select `--localhost --url http://localhost:8097`.
Compose binds both `127.0.0.1` and `::1` so either localhost resolution reaches the
same application. Run the CLI with a project-specific `TESTRIGOR_CLI_HOME` so its
tunnel configuration is isolated from other projects on the workstation.

This smoke overlaps native lead CRUD intentionally: it first establishes cloud
browser connectivity before expanding into conversion and related-record checks.
Both cases and their three rules passed five consecutive full cloud runs against
source `d3c0bc80dea550721e598833b9f4498d926e22ed`, with automatic retries disabled:

- `BQmEkkgfv3YcXCPjp`
- `9MCkXL4ayFtp3E7Wg`
- `QajDNCYjQkWwr976N`
- `a4Ea6LPcD7buyhAqC`
- `Hj7a9AZhzctvBWqo3`

Each run executed both cases, exited successfully, and reported no JUnit failures,
errors or skips. The final cleanup check found zero active leads, contacts and
accounts. This evidence covers the fixed local PHP 8.2.36 / MariaDB 10.11.20
environment, CLI 3.0.0, and the tested case/rule hashes. The CI runner and these
documentation changes were added afterward. Separate final full runs also passed:
`qRhKaFZh9KN8dqxF9` against the same current-default source and
`uA74taA2ri2umSgmZ` against release tag `v7.15.2`
(`d6bca97a0159ec019a969b86eca32affab3beb7c`). The release used a separate
source-built instance, credentials and volumes on port 8107; it was one clean
full pass, not five-run release reliability or a vendor binary-package test.
The expanded 15-case hosted CI pass and current activation state are recorded
in [PHASE5.md](PHASE5.md).

See [CI.md](CI.md) for the manual workflow, suite prerequisites, maintenance and
removal procedure. Running the CLI sends data and screenshots to testRigor. Use
synthetic records in a dedicated suite whose visibility the owner has reviewed.
