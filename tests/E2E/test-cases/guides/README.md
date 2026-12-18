# Browser test examples

These five runnable examples demonstrate reusable rules, generated data, saved
state assertions and cleanup. Their CRUD paths intentionally overlap native
acceptance coverage; [verification](../../VERIFICATION.md) records the tested scope.

| Example | Pattern | Unique label |
| --- | --- | --- |
| GUIDE-01: account creation/edit/deletion | Nested rules, unique name and save/reload assertions. | `suitecrm-guide-account` |
| GUIDE-02: contact creation/edit/deletion | Visible field captions and saved title/department. | `suitecrm-guide-contact` |
| GUIDE-03: required lead last name | Negative validation followed by a successful control on the same form. | `suitecrm-guide-validation` |
| GUIDE-04: product catalog maintenance | Saved cost/price, price update and cleanup. | `suitecrm-guide-product` |
| GUIDE-05: login/logout | Invalid password, valid runtime credentials, logout and fresh login. | `suitecrm-guide-auth` |

Use the [README's setup and run command](../../README.md#run-browser-cases),
replacing its label with `suitecrm-guide` for all five examples, or one unique
label above. Keep the recursive case glob and all rules. Expected JUnit counts
are five for the guide group and one for a unique guide label. Supply runtime
credentials through the private variables file and use an idle dedicated suite.

Rule names invoke files under `rules/`. For example, `suitecrm-create-account`
invokes account navigation, generates `e2eAccountName` and reuses it in assertions.
Control captions describe what the user sees; positional qualifiers distinguish
repeated captions. A successful save/reload check demonstrates persistence.

Before executing edited examples, validate their syntax with all local rules:

```bash
testrigor test-suite validate-syntax "$TESTRIGOR_SUITE_ID" \
  --test-cases-path 'tests/E2E/test-cases/guides/*.yaml' \
  --rules-path 'tests/E2E/rules/*.txt'
```

Syntax validation makes no browser execution claim. Check the CLI exit, fresh
JUnit count/outcomes and screenshots after a run. If cleanup is interrupted,
preserve the run ID and generated record identities before removing those records.
