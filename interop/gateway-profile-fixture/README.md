# Gateway profile simulated conformance fixture

**Lifecycle** Roadmap proposal (draft)  
**Applies to** [Gateway-to-world integration profile](../gateway-profile.md) `0.1.0-draft.2` and the [Passport v1 mapping](../gateway-profile-passport-v1-mapping.md)

Status: every case is NOT_RUN. Nothing in this folder has been executed against any world, gateway or adapter. The runner script was written and parse-checked only. A result becomes PASS only when someone runs it against a named adapter and keeps the results file as evidence bound to the exact revision, subject and environment, as the [standards lifecycle](../../GOVERNANCE.md) requires.

The supersession cases are SIMULATED. They use a simulated status source and a simulated supersession operation. They do not show that any operator has enabled supersession. Both live pilot acceptance boxes on the pilot issue stay open regardless of any result here.

## Purpose

One set of cases that can later be run against two kinds of subject without change:

- `world`: a world.evr world, or the entry component of any world, that accepts slips from a gateway.
- `gateway`: an issuer and its redemption endpoint, for example the EverArcade gateway once its adapter is ready.

Passport is optional. A world.evr world that does not use a gateway has nothing to run here.

## Files

| File | Purpose |
| --- | --- |
| `cases.tsv` | The case list with id, title, which target it applies to, configuration, whether it is simulated, the expected result and the status. Status is NOT_RUN for every case. |
| `steps/FX-nn.steps` | The steps of one case, one per line. A step reads `operation arguments => expected`. Lines starting with a hash are comments. |
| `outcome-map.passport-v1.tsv` | The translation from the first binding's wire values to the profile outcome codes. Wire values are not renamed. |
| `identities.txt` | Synthetic markers that must never appear in any output. The adapter seeds its members with them. |
| `wire-examples/` | Synthetic JSON for the first binding: a challenge request and answer, a slip, a redemption request, and the answers. |
| `run-fixture.sh` | A plain bash runner. Not executed by its author. |

## Cases

| ID | Case | Applies to | Config | Simulated | Expected | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FX-01 | Successful entry | both | recovery-off | no | admit, one entry | NOT_RUN |
| FX-02 | Two simultaneous redemptions, exactly one winner | both | recovery-off | no | one admit, the other `used`, one entry | NOT_RUN |
| FX-03 | Wrong action | both | recovery-off | no | `scope-mismatch`, grant not spent | NOT_RUN |
| FX-04 | Wrong world | both | recovery-off | no | `scope-mismatch`, no entry | NOT_RUN |
| FX-05 | Wrong session | both | recovery-off | no | `scope-mismatch`, grant not spent | NOT_RUN |
| FX-06 | Expiry at the exact boundary | both | recovery-off | no | admit just before, `expired` at expiry | NOT_RUN |
| FX-07 | Required status check unavailable | both | recovery-on | yes | `check-unavailable`, no entry, grant not spent | NOT_RUN |
| FX-08 | World cannot reach or understand the redemption endpoint | world | recovery-off | no | `check-unavailable` each time, no entry | NOT_RUN |
| FX-09 | Replay after success | both | recovery-off | no | admit, then `used`, one entry | NOT_RUN |
| FX-10 | Member not eligible | both | recovery-off | no | `not-eligible`, no slip | NOT_RUN |
| FX-11 | Supersession first, then presentation | both | recovery-on | yes | `revoked`, no entry | NOT_RUN |
| FX-12 | Redemption first, then supersession | both | recovery-on | yes | first entry stands, later presentation `used` | NOT_RUN |
| FX-13 | New slip requested by the old wallet | both | recovery-on | yes | `not-eligible`, a separate case from FX-11 | NOT_RUN |
| FX-14 | Redemption and supersession at the same time | both | recovery-on | yes | one serialized result, never an entry after supersession | NOT_RUN |
| FX-15 | No-recovery configuration | both | recovery-off | no | supersession unsupported, slip redeems normally | NOT_RUN |
| FX-16 | No wallet or credential identifier in outputs or logs | both | recovery-off | no | clean | NOT_RUN |

In the first binding, FX-11 expects the wire value `slip-revoked`, FX-12 expects `slip-consumed` on the later presentation, FX-07 expects `status-unavailable`, and FX-13 expects `not-eligible`.

## Adapter contract

The adapter is an executable the runner calls as `ADAPTER operation arguments...`. It prints one line and exits with status 0. Unknown or unsupported operations print `unsupported`, and the runner then marks the case NOT_APPLICABLE. The adapter reports profile outcome codes, translating from wire values.

| Operation | Arguments | Answer |
| --- | --- | --- |
| `reset` | `recovery-off` or `recovery-on` | `ok`. Clears all state and sets the configuration. A subject that cannot be configured prints `unsupported`. |
| `member` | name, `eligible` or `ineligible` | `ok`. The adapter gives the member synthetic identifiers taken from `identities.txt`. |
| `challenge` | variable, scope, session | `ok`. Starts a challenge and stores it under the variable. |
| `issue` | slip variable, challenge variable, member | `issued`, or a denial code such as `not-eligible`. |
| `redeem` | slip variable, scope, session | An outcome code. Calls the redemption endpoint through the entry path. |
| `redeem-parallel` | slip variable, scope, session, count | `one-admit-rest:` followed by the code of the others, or a short description of what happened. |
| `status` | `available` or `unavailable` | `ok`. Controls the simulated status source. |
| `clock` | slip variable, `before-expiry` or `at-expiry` | `ok`. Needs a controlled clock. |
| `supersede` | member | `done`, or `unsupported` when the configuration is `recovery-off`. SIMULATED. |
| `race-redeem-supersede` | slip variable, scope, session, member | The redemption outcome code. Runs both at the same time. |
| `transport` | `ok`, `unreachable`, `timeout` or `garbage` | `ok`. World side only. |
| `assert-entries` | count | `ok` or a short mismatch description. Counts entries the entry component granted. |
| `assert-entries-consistent` | slip variable | `ok` when the entry count agrees with the race outcome. |
| `scan-logs` | none | `clean` or `found`. Scans the subject's own logs for the markers. |

The runner itself handles `scan-outputs`, which scans everything the adapter printed during the case for the markers in `identities.txt`.

## Running it later

```
ADAPTER=/path/to/world-adapter TARGET=world OUT=/path/to/new-world-results.tsv bash run-fixture.sh
ADAPTER=/path/to/gateway-adapter TARGET=gateway OUT=/path/to/new-gateway-results.tsv bash run-fixture.sh
```

The runner refuses to overwrite an existing results file and never edits the fixture. Keep each results file with the adapter version, the profile revision, the fixture revision and the environment. A report quotes PASS, FAIL, NOT_RUN and NOT_APPLICABLE per case, and keeps the SIMULATED label on every supersession case.

## Not covered

- Live behavior of any gateway, wallet application or ledger.
- Whether an operator has enabled supersession.
- Local signature verification by a world, because no signed-bytes format is published.
- The live pilot acceptance tests, which stay open.
