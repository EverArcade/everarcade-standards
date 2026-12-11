# Gateway profile simulated conformance fixture

**Lifecycle** Roadmap proposal (draft)  
**Applies to** [Gateway-to-world integration profile](../gateway-profile.md) `0.1.0-draft.4` and the [Passport v1 mapping](../gateway-profile-passport-v1-mapping.md)

Status: every case is NOT_RUN. Nothing in this folder has been executed against any world, issuer or adapter. The runner script was parse-checked with `bash -n` only. A result becomes PASS only when someone runs it against a named adapter and keeps the results file as evidence bound to the exact revision, subject and environment, as the [standards lifecycle](../../GOVERNANCE.md) requires.

The recovery cases are SIMULATED, using a simulated status source and a simulated supersession, while the live reissue policy is unresolved. They do not show that any operator has enabled supersession. Both live pilot acceptance boxes on the pilot issue stay open regardless of any result here.

## Purpose

One set of cases that can later be run without change against:

- `world`: a world.evr world and its entry component, against a simulated or real issuer.
- `gateway`: the EverArcade gateway, driven through the pilot entry path, once its adapter is ready.

Passport is optional. A world.evr world that does not accept outside slips has nothing to run here.

## Files

| File | Purpose |
| --- | --- |
| `cases.tsv` | Case list: id, title, target, configuration, simulated or not, expected result, status. Status is NOT_RUN for every case. |
| `steps/FX-nn.steps` | The steps of one case. A step reads `operation arguments => expected`. Every step, setup included, carries an expectation. Lines starting with a hash are comments. |
| `capabilities.tsv` | For each operation and each target: `required`, `optional`, or `with-supersede` (required when the adapter declares `supersede`, otherwise optional). |
| `outcome-map.passport-v1.tsv` | Translation from the first binding's wire values to the profile outcome codes. Wire values are not renamed. |
| `identities.txt` | Synthetic markers that must never appear in any output. The adapter seeds its members with them. |
| `wire-examples/` | Synthetic JSON for the first binding. |
| `run-fixture.sh` | A plain bash runner. Parse-checked only. Not executed. |

## Cases

| ID | Case | Target | Config | Simulated | Expected | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FX-01 | Successful entry | both | recovery-off | no | admit, one consumption, one entry | NOT_RUN |
| FX-02 | Two simultaneous redemptions | both | recovery-off | no | one admit and one `used`, exactly one consumption at the issuer, exactly one entry through the entry path | NOT_RUN |
| FX-03 | Wrong action | both | recovery-off | no | `scope-mismatch`, no consumption, later correct redemption admits once | NOT_RUN |
| FX-04 | Wrong world | both | recovery-off | no | `scope-mismatch`, no consumption, no entry | NOT_RUN |
| FX-05 | Wrong session | both | recovery-off | no | `scope-mismatch`, no consumption, later correct redemption admits once | NOT_RUN |
| FX-06 | Expiry at the exact boundary | both | recovery-off | no | admit just before expiry, `expired` at expiry | NOT_RUN |
| FX-07 | Required status check unavailable | both | recovery-on | yes | `check-unavailable`, no consumption, no entry | NOT_RUN |
| FX-08 | World cannot reach or understand the redemption endpoint | world | recovery-off | no | `check-unavailable` each time, no entry | NOT_RUN |
| FX-09 | Replay after success | both | recovery-off | no | admit, then a later presentation gives no second entry. Its answer is OPEN: `already-entered` or `used`. One consumption, one entry | NOT_RUN |
| FX-10 | Member not eligible | both | recovery-off | no | `not-eligible`, no entry | NOT_RUN |
| FX-11 | Supersession first, then presentation | both | recovery-on | yes | `revoked`, no consumption, no entry | NOT_RUN |
| FX-12 | Redemption first, then supersession | both | recovery-on | yes | first entry stands. A later presentation gives no second entry. Its answer is OPEN: `already-entered` or `used` | NOT_RUN |
| FX-13 | New slip requested by the old wallet | both | recovery-on | yes | `not-eligible`, a separate case from FX-11 | NOT_RUN |
| FX-14 | Redemption and supersession race | both | recovery-on | yes | the reported commit order, the follow-up answer, the consumption count and the entry count all match the order that won | NOT_RUN |
| FX-15 | Supersession not enabled | both | recovery-off | no | setting reported as not enabled, slip redeems normally | NOT_RUN |
| FX-16 | No wallet or credential identifier in outputs or logs | both | recovery-off | no | clean | NOT_RUN |
| FX-17 | Lost answer, then retry | both | recovery-off | no | no entry while the answer is lost, then at most one entry in total. The retry answer is OPEN: `admit` or `used` | NOT_RUN |

In the first binding, FX-11 expects `slip-revoked`, FX-07 expects `status-unavailable`, and FX-13 expects `not-eligible`. For FX-09, FX-12 and FX-17, and for the follow-up of FX-14 when redemption won, the answer to a later presentation or retry is OPEN pending the operator (OPEN-5). The documented open alternatives are the original `pass`, which the world reports as `already-entered` when the triple was already entered, and `slip-consumed`. The fixture accepts either and asserts only that no second entry happens.

## Adapter contract

The adapter is an executable called as `ADAPTER operation arguments...`. It prints one line and exits with status 0. Any other exit status makes the case FAIL. The answer `unsupported` makes the case FAIL.

Before any case, the runner calls `ADAPTER capabilities`. The adapter prints the operations it supports, one per line. If a case needs an operation the adapter did not declare, the case is NOT_APPLICABLE only when `capabilities.tsv` marks that operation optional for the target. Otherwise the case is FAIL. A case in the `recovery-on` configuration also needs `supersede`.

| Operation | Arguments | Answer |
| --- | --- | --- |
| `capabilities` | none | The supported operations, one per line. |
| `reset` | `recovery-off` or `recovery-on` | `ok`. Clears all state and sets the configuration. |
| `member` | name, `eligible` or `ineligible` | `ok`. Seeds the member with synthetic identifiers from `identities.txt`. |
| `challenge` | variable, scope, session | `ok`. Starts a challenge and stores it under the variable. |
| `issue` | slip variable, challenge variable, member | `issued`, or a denial code such as `not-eligible`. |
| `redeem` | slip variable, scope, session | `admit`, `already-entered`, or a denial code. Runs through the entry path. `already-entered` means the issuer returned success for a triple the world had already marked entered, and the world refused a second entry. |
| `redeem-parallel` | slip variable, scope, session, count | `one-admit-rest:` followed by the code the others received, or a short description of what happened instead. |
| `consumes` | slip variable | The number of successful consumptions of that grant at the issuer. |
| `entries` | none | The number of entries the entry component granted since `reset`. |
| `status` | `available` or `unavailable` | `ok`. Controls the simulated status source. |
| `recovery-setting` | none | `enabled` or `not-enabled`. |
| `clock` | slip variable, `before-expiry` or `at-expiry` | `ok`. Needs a controlled clock. Optional. |
| `transport` | `ok`, `unreachable`, `timeout`, `garbage` or `lose-response` | `ok`. Controls the path between the world and the issuer. `lose-response` lets the issuer process the next request and drops its answer. Required for `world`, optional for `gateway`. |
| `supersede` | member | `done`. SIMULATED. Optional. |
| `race-redeem-supersede` | slip variable, scope, session, member | The redemption answer. Starts both at the same time. Required when `supersede` is declared. |
| `commit-order` | slip variable | `redeem-first` or `supersede-first`, as recorded by the issuer. Required when `supersede` is declared. |
| `scan-logs` | none | `clean` or `found`, after scanning the subject's own logs for the markers. |

The runner itself handles `scan-outputs`, which scans everything the adapter printed during the case for the markers.

Expectation forms: a plain value must match exactly; `either:a|b` accepts either value and records which one happened; `after:a=x,b=y` requires `x` if the last recorded branch was `a`, and `y` if it was `b`. This is how FX-14 checks that the follow-up results match the winning commit order and FX-17 checks that each retry is one of the open alternatives and gives no second entry.

## Running it later

```
ADAPTER=/path/to/world-adapter TARGET=world OUT=/path/to/new-world-results.tsv bash run-fixture.sh
ADAPTER=/path/to/gateway-adapter TARGET=gateway OUT=/path/to/new-gateway-results.tsv bash run-fixture.sh
```

The runner refuses to overwrite an existing results file and never edits the fixture. Keep each results file with the adapter version and its declared capabilities, the profile revision, the fixture revision and the environment. A report quotes PASS, FAIL, NOT_RUN and NOT_APPLICABLE per case, with the reason for each NOT_APPLICABLE, and keeps the SIMULATED label on every recovery case.

## Not covered

- Live behavior of any issuer, wallet application or ledger.
- Whether an operator enables supersession.
- Local signature verification by a world.
- The live pilot acceptance tests, which stay open.
