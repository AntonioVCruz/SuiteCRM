# Optional browser E2E tests

This suite checks saved business outcomes in SuiteCRM 7 through testRigor's
cloud Chrome browser. It contains ten main cases, five teaching examples and
fourteen reusable rules. It complements the existing Codeception/PHPUnit tests.
See [coverage](COVERAGE.md), [CI operation](CI.md), [verification](VERIFICATION.md)
and the [guide examples](test-cases/guides/README.md).

## Install the local application

Run these commands from the repository root in Bash. Prerequisites are Docker
with Compose, Git and OpenSSL. On Windows use Git Bash, or WSL with Docker access.

```bash
bash tests/E2E/scripts/install-suitecrm.sh install
bash tests/E2E/scripts/install-suitecrm.sh status
```

The installer builds the checked-out source with Composer's lockfile, creates
separate application/database volumes and binds port 8097 to IPv4/IPv6 localhost.
The database has no published port. The first installation creates credentials
in ignored `tests/E2E/.env`; later installations preserve existing data.
Keep credentials, application configuration and raw installation logs private.

| Setting | Purpose |
| --- | --- |
| `E2E_ENV_FILE` | Select a private environment file outside checkout if preferred. Use the same file for later lifecycle commands. |
| `E2E_PROJECT_NAME` | Select an isolated Compose project; default `suitecrm-e2e`, other names must start with `suitecrm-e2e-`. |
| `E2E_PORT` | Select a free localhost port before creating a new environment file. |

For a different source revision, use a new project and environment file. Existing
volumes reject a changed source marker. Base images are pinned by digest; Debian
package repositories and Composer downloads remain external build dependencies.

## Run browser cases

Use Node 22.15.0 and CLI 3.0.0. Configure a dedicated Chrome suite with one
sequential node and automatic retries disabled. Review its visibility and
retention: execution sends synthetic test data and screenshots to testRigor.
Confirm the suite is idle and coordinate other users before submitting a run;
starting another run on the same suite can cancel the active execution.

Set `TESTRIGOR_SUITE_ID` and supply an authorized token through
`TESTRIGOR_API_KEY` in the environment. Create a private JSON variables file,
map `e2eUsername` and `e2ePassword` to `E2E_ADMIN_USER` and `E2E_ADMIN_PASSWORD`
from the generated environment, and set `E2E_VARIABLES_FILE` to its path.
Use ignored `tests/E2E/.secrets/` or a location outside checkout for that file.

```bash
npm install --global @testrigor/testrigor-cli@3.0.0
mkdir -p tests/E2E/.runtime
export TESTRIGOR_CLI_HOME=tests/E2E/.runtime/cli-home
E2E_RUN_REF="$(git symbolic-ref --quiet --short HEAD || git rev-parse --short HEAD)"
testrigor test-suite run "$TESTRIGOR_SUITE_ID" \
  --localhost --url http://localhost:8097 \
  --test-cases-path 'tests/E2E/test-cases/**/*.yaml' \
  --rules-path 'tests/E2E/rules/*.txt' \
  --variables-path "$E2E_VARIABLES_FILE" \
  --labels suitecrm-phase4 \
  --branch "$E2E_RUN_REF" --commit "$(git rev-parse HEAD)" \
  --junit-report-save-path "tests/E2E/.runtime/results-$(date -u +%Y%m%dT%H%M%SZ).xml"
```

This selects all fifteen cases. For a custom port, change `--url` to match the
installed instance. [Coverage](COVERAGE.md) lists the available label scopes.
Retain the CLI exit, fresh JUnit report, run ID, tested source and file hashes.
For the full scope, require fifteen passed executions with zero failures,
errors or skips. A failed case can leave its generated records behind; preserve
the evidence and identify those records before cleanup.

## Offline runner tests

With Python 3 installed, run:

```bash
python3 -m unittest discover -s tests/E2E/tests -v
```

These standard-library tests require no Docker, CLI, credentials or network.
They use temporary fixtures and reject real external commands/connections.
They have been checked on Python 3.12 and 3.13.

## Stop or reset

Use `restart`, `logs` or `stop` as the installer script's argument. `stop`
preserves both volumes; `logs` prints output that should be handled privately.
Reset deletes the selected project's database/application volumes, including
uploads, configuration and sessions, then reinstalls with the existing credentials:

```bash
E2E_CONFIRM_RESET=suitecrm-e2e bash tests/E2E/scripts/install-suitecrm.sh reset
```

Use reset only for a disposable harness-owned project, with the confirmation
matching its `E2E_PROJECT_NAME`. See [CI.md](CI.md) for hosted execution and removal.
