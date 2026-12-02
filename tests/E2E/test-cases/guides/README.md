# SuiteCRM examples for testRigor

These five examples demonstrate how to express core SuiteCRM workflows as
readable browser tests. They intentionally overlap native acceptance tests.
Their browser verification status is recorded in [PHASE4.md](../../PHASE4.md).

## Before running

Start the isolated source build using the [harness README](../../README.md).
Use a dedicated approved Chrome web suite, one sequential test node, and disabled
automatic retries. Coordinate with anyone else using that suite: starting a run
can cancel another active run. The CLI sends test data and screenshots to the
service, so use synthetic data and the suite visibility intended by its owner.

Supply the PAT through `TESTRIGOR_API_KEY`, the suite through
`TESTRIGOR_SUITE_ID`, and a private JSON variables file through
`E2E_VARIABLES_FILE`. Map `e2eUsername` and `e2ePassword` to the account generated
by the installer. Keep those values outside version control. See
[CI.md](../../CI.md) for the token and runtime-variable handling.

From the repository root in Bash, create the ignored report directory and run:

```bash
npm install --global @testrigor/testrigor-cli@3.0.0
mkdir -p tests/E2E/.runtime
testrigor test-suite run "$TESTRIGOR_SUITE_ID" \
  --localhost --url http://localhost:8097 \
  --test-cases-path 'tests/E2E/test-cases/**/*.yaml' \
  --rules-path 'tests/E2E/rules/*.txt' \
  --variables-path "$E2E_VARIABLES_FILE" \
  --labels suitecrm-guide \
  --branch "$(git branch --show-current)" --commit "$(git rev-parse HEAD)" \
  --junit-report-save-path tests/E2E/.runtime/guides.xml
```

The environment URL belongs in the run configuration. A test starts on that URL
automatically, so its steps begin with login. To run only the customer account
example, replace the label with `suitecrm-guide-account`. Use a new report path
for every run if retaining previous evidence.

## Reading and adapting the examples

`GUIDE-01` starts with `suitecrm-login` and `suitecrm-create-account`. Those names
invoke text files under `rules/`; account creation itself invokes the navigation
rule. The account name is generated per execution, saved as `e2eAccountName`,
and reused by assertions. After changing the phone and description, the example
saves and reloads before checking them, then deletes its own account.

`GUIDE-02` uses the same pattern for a contact's title and department. Controls
are identified by their visible captions, such as `Job Title`, rather than CSS
or XPath. When captions repeat, use a visible positional qualifier and verify
the resulting saved values.

`GUIDE-03` attempts to save a lead without its required last name, checks the
visible validation message and retained description, then supplies a unique last
name and successfully saves. The successful control prevents a broken form that
rejects every input from passing the example.

`GUIDE-04` creates a synthetic catalog product, checks the saved cost and price,
changes the price, and reopens the saved record to verify it. `GUIDE-05` pairs an
invalid-password check with valid runtime credentials, logout and a fresh login.
Neither example requires real customer data or an external email service.

Before running edited steps, use strict syntax validation with all local rules:

```bash
testrigor test-suite validate-syntax "$TESTRIGOR_SUITE_ID" \
  --test-cases-path 'tests/E2E/test-cases/guides/*.yaml' \
  --rules-path 'tests/E2E/rules/*.txt'
```

A syntax pass establishes that the language parses. Check the CLI exit code,
JUnit case count and failures, and cloud screenshots to establish execution.
If a case fails before cleanup, preserve its run ID and generated record name;
clean only those identified records after the run has finished.
