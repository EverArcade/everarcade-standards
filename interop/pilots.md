# Integration pilots

Both pilots use synthetic fixtures and record the exact package, implementation, fixture and policy revisions. PASS requires a named test or reviewer artifact. Record any unexecuted case as NOT_RUN.

## Paid world session

Run the [synthetic reference checks](conformance/pilots/README.md) and see the [recorded result](conformance/pilots/evidence.json).

**Build** A world publishes a fixed-price quote with asset, amount, expiry and policy-authorized collection destination. The client references that quote when paying. A fixture-backed XRPL adapter supplies validated-payment observations with network, ledger position, transaction ID, destination, delivered asset and delivered amount. The treasury journal posts the matched payment once. The admission service grants a scoped entitlement and the world consumes it atomically. A separately authorized refund becomes a settlement intent and updates entitlement status under the declared refund policy once the refund is confirmed.

**Acceptance tests**

| Case | Expected result |
| --- | --- |
| Valid payment and join | One journal posting, one scoped entitlement, one successful redemption. |
| Duplicate observation, retry or concurrent redemption | One posting and one successful redemption across retries and concurrent attempts. |
| Wrong network, issuer, asset, destination, amount or quote reference | No entitlement. The unmatched observation is recorded for reconciliation. |
| Pending, late or ambiguous confirmation | No admission until the declared policy resolves the observation. Late receipts follow the quoted policy and remain reconcilable. |
| Concurrent spend, stale approval or insufficient available balance | No overspend. Refuse an invalid approval and record the policy decision. |
| Confirmed partial or full refund | Post the refund once, reconcile the balance, and apply the declared entitlement rule. |

**Evidence to publish** Quote and policy fixtures, settlement observations and refusal reasons, accounting journal and reconciliation report, entitlement and consumption receipts, and a named test result covering each case.

**Standards exercised** [Offers and admission](modules/admission-commerce.md), [treasury policy and accounting](modules/treasury-policy-accounting.md), [settlement](modules/settlement.md), and [admission](modules/passport.md).

## Sensor replay

Run the [synthetic reference checks](conformance/pilots/README.md) and see the [recorded result](conformance/pilots/evidence.json).

**Build** Use a toy equipment twin with a timestamped temperature stream, explicit units and a versioned channel mapping. An adapter imports a finite recorded feed. The twin projects observations into world inputs and evaluates freshness from recorded clock advances. Its outputs expose observed measurements, a simulated estimate and a synthetic command intent separately. Include a gap, duplicate, late observation and a correction targeting a previously applied event.

**Acceptance tests**

| Case | Expected result |
| --- | --- |
| Normal feed and offline replay | The same state commitments, watermark and freshness transitions from the same initial package and recorded inputs. |
| Missing sample or expired freshness window | Explicit stale or incomplete state according to policy. |
| Duplicate and late observations | Duplicate has no second effect. Late sample follows recorded ordering policy and keeps its source lineage. |
| Corrected observation | Original and correction are traceable. The declared correction policy yields the expected new state. |
| Wrong source, channel or incompatible unit | Observation is refused or quarantined, with no authoritative state update. |
| Prediction, command and command acknowledgement | Each stays distinguishable from observations and leaves the observed-state watermark unchanged. |

**Evidence to publish** Source mapping and clock policy, synthetic feed, initial and final checkpoints, journal and freshness trace, refusal records, and an independent offline verifier result.

**Standards exercised** [Twin synchronization](modules/twin-synchronization.md), [external observations](modules/effects.md), [model state](modules/model-state.md), and [replay evidence](modules/evidence.md).
