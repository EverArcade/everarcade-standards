# Gateway profile conformance

**Lifecycle** Roadmap proposal (draft for Candidate Standard review)  
**Applies to** [Gateway-to-world integration profile](gateway-profile.md) `0.1.0-draft.1`  
**Builds on** [conformance](modules/conformance.md) at `0.1.0-candidate.1`  
**Baseline commit** `4309bff0a00c27efe4ad3e3386106213e8c41df2`

Nothing here has been run. No implementation has executed any vector. A self-assessment is a claim by the implementer. Under the [standards lifecycle](../GOVERNANCE.md), PASS needs a named test or reviewer artifact bound to the exact revision, the evaluated subject and the environment. Anything else is NOT_RUN.

## Conformance levels

A level is a claim about one gateway, one consumer, or both, at a named profile revision. Each level includes the one before it.

| Level | Name | Adds |
| --- | --- | --- |
| G1 | Declared | Slip fields as named in the profile, no wallet or credential identifier in any slip or outcome, the eight outcome codes with the stated order, the advertisement, and a membership check that never asks for value. |
| G2 | Admission-safe | Atomic single-use redemption at the grant consumer, retry returns the original outcome, fail-closed behavior, and durable used state across restart and restore. |
| G3 | Recovery-aware | Either `recovery: none` declared with its effects, or `recovery: supersession` with every recovery requirement, including the answer for an unexpired slip of the old holder once an operator approves one. |
| G4 | Gate-ready | G3 plus a signed advertisement published through discovery, a conformance claim in the conformance module form, a named revocation owner, named privacy observers, and independent producer and consumer evidence. |

G4 is the level that a later connection of many gateways would rely on. See [Joining the gate system](#joining-the-gate-system-intended).

## Self-assessment checklist

An outside group can answer each line with one of: PASS (with the artifact named), FAIL, or NOT_RUN. A blank line is NOT_RUN.

### G1

- [ ] Every slip has `profile`, `issuer`, `world`, `action`, `challenge_id`, `expires_at`, `proof_type`, `grant_id` and `signature`, or the advertisement maps each to your own names.
- [ ] The signature covers all other fields, the profile revision and a context naming the issuer.
- [ ] No slip, outcome code, error text or world-side log carries a wallet address, a credential or NFT ID, or a value from which one is derived.
- [ ] The wallet signing request is a sign-in challenge only. It names your exact domain. It never contains a payment, a transfer, a trust-line or allowance, a transaction signature, a permission change, or a request for a seed or key.
- [ ] The `challenge_id` shown to the world never enters the wallet signing request.
- [ ] The slip lifetime is short, declared, and the consumer treats now at or after `expires_at` as expired.
- [ ] The eight outcome codes are returned with the stated meanings and the stated order of precedence.
- [ ] An incomplete or failed lookup returns `check-unavailable`, never `not-eligible`.
- [ ] `scope-mismatch` goes only to an authenticated world and never discloses another world's grant.
- [ ] An unknown major version, required extension or `proof_type` returns `unsupported`.
- [ ] The advertisement fills in every role and states the retention for records that link a challenge to a wallet.

### G2

- [ ] The grant consumer performs authentication, session binding, signature, scope, expiry and recovery-state checks, and the change from `issued` to `used`, in one atomic transition.
- [ ] Entry is granted only after that transition commits.
- [ ] Under N concurrent redemptions of one grant, exactly one is admitted and the rest receive `used`.
- [ ] A retry of the same redemption from the same session returns the original outcome and never a second entry.
- [ ] A retried issuance for one challenge returns the same slip with the same expiry.
- [ ] Used grants stay used after restart, failover and restore, and a restore from older state does not reopen a used grant.
- [ ] When a needed state source is unreachable, nothing is admitted.
- [ ] The single-use test runs against the grant consumer itself, not only against a user interface or the issuer.

### G3

- [ ] The advertisement declares `recovery: none` or `recovery: supersession`.
- [ ] If `none`: `superseded` is never returned, and the advertisement says how a member who loses a wallet is handled.
- [ ] If `supersession`: the new holder passes after the supersession commits.
- [ ] If `supersession`: the old holder is denied a new slip even while still holding the original credential.
- [ ] If `supersession`: an unexpired slip issued to the old holder before the supersession returns `superseded` when presented after the supersession commits (the PROPOSED answer in the profile, pending operator approval), and a redemption that committed first stands.
- [ ] If `supersession`: a redemption and a supersession race to exactly one result, and there is never an entry after the supersession commit.
- [ ] If `supersession`: an issuance in progress when the supersession commits yields no usable slip.
- [ ] If `supersession`: an unreachable recovery state returns `check-unavailable`.
- [ ] If `supersession`: the recovery authority is named, and a restore from older state does not let a superseded wallet obtain a fresh slip.

### G4

- [ ] The advertisement is signed and published through discovery, and two independent registries resolve the same descriptor.
- [ ] A conformance claim names the profile revision, the implementation and artifact digests, the suite revision, the environment, and PASS, FAIL or NOT_RUN per requirement.
- [ ] A revocation owner and the parties that can observe privacy-relevant records are named.
- [ ] An independent consumer and an independent producer each ran the vectors against the other, with evidence references.
- [ ] A scan of world-side schemas, records and logs for wallet and credential identifiers is attached.

## Example vectors

Every row is an example and is NOT_RUN. Values are synthetic. A real suite needs exact bytes or reproducible fixture generation, a runner and immutable evidence references, as the [contributor workflow](README.md#contributor-workflow) requires. Vectors marked recovery apply only to G3 with `recovery: supersession`.

| ID | Case | Setup | Expected outcome | Status |
| --- | --- | --- | --- | --- |
| GV-01 | Valid slip | Eligible member, fresh slip, correct world and action | One admission | NOT_RUN |
| GV-02 | Wrong world | Slip for another world presented | `scope-mismatch`, no admission | NOT_RUN |
| GV-03 | Wrong action | Slip for the right world, another action | `scope-mismatch`, no admission | NOT_RUN |
| GV-04 | Expired | Present at one tick before expiry, then at expiry | Admitted before, `expired` at the exact expiry time | NOT_RUN |
| GV-05 | Used, sequential | Redeem, then present again | First admitted, second `used` | NOT_RUN |
| GV-06 | Used, concurrent | N simultaneous redemptions of one grant against the grant consumer | Exactly one admission, N minus one `used` | NOT_RUN |
| GV-07 | Retry | Same session repeats a redemption that already committed | The original outcome, no second admission | NOT_RUN |
| GV-08 | Not eligible | Member checked and found ineligible | `not-eligible`, no slip | NOT_RUN |
| GV-09 | Check unavailable | State source down during eligibility or redemption | `check-unavailable`, no admission, distinct from GV-08 | NOT_RUN |
| GV-10 | Incomplete evidence | Lookup returns a partial or stale answer | `check-unavailable`, never `not-eligible` | NOT_RUN |
| GV-11 | Invalid slip | Altered field, bad signature, or no matching record | `invalid`, no admission | NOT_RUN |
| GV-12 | Unsupported | Unknown major version, or required extension | `unsupported`, no admission | NOT_RUN |
| GV-13 | Precedence | A slip that is both wrong-scope and expired | `scope-mismatch` (order 3 before order 4) | NOT_RUN |
| GV-14 | Recovery: new holder | Supersession committed, new holder requests a slip | Slip issued, one admission | NOT_RUN |
| GV-15 | Recovery: old holder, new slip | Supersession committed, old holder still holds the original credential | No slip. `superseded` or `not-eligible` as declared | NOT_RUN |
| GV-16 | Recovery: old holder, unexpired slip (PROPOSED answer) | Slip issued to the old holder, then supersession commits, then the slip is presented before its expiry | `superseded`, no admission | NOT_RUN |
| GV-17 | Recovery: redeemed first | The old holder's slip is redeemed, then supersession commits | The earlier admission stands | NOT_RUN |
| GV-18 | Recovery: race | Redemption and supersession commit concurrently | One serialized result, no admission after the supersession commit | NOT_RUN |
| GV-19 | Recovery: unavailable | Recovery state unreachable at presentation | `check-unavailable`, no admission | NOT_RUN |
| GV-20 | Restart and restore | Restart and restore after a used grant and after a supersession | Both stay unusable. A superseded wallet gets no fresh slip from stale state | NOT_RUN |
| GV-21 | Privacy scan | Inspect slips, outcomes, world-side schema and logs | No wallet or credential identifier | NOT_RUN |
| GV-22 | No value requested | Inspect the wallet signing request | Sign-in challenge only, exact domain named, no payment, transfer, permission change, seed or key | NOT_RUN |

GV-16 is an example for a PROPOSED answer. It has no standing until an operator approves the answer and the approval is recorded next to it.

## Reporting a result

Report PASS, FAIL or NOT_RUN for each requirement and each vector, per the [conformance](modules/conformance.md) module. A claim names the implementation, the profile revision, the suite revision, the environment and the evidence. Missing evidence is NOT_RUN. A clean self-assessment is a claim and is not a certification.

## Joining the gate system (intended)

This section describes an intended path. The repository does not yet define a gate system, and nothing below is implemented, scheduled or promised.

The intention is that gateways at G4 can later be connected through one shared gate system, so that a member of any connected gateway can be admitted to any connected world under that world's own rules. The existing modules already supply the building blocks:

1. **Advertise.** The gateway publishes its signed advertisement through [discovery](modules/discovery.md).
2. **Claim.** The gateway attaches a G4 conformance claim in the [conformance](modules/conformance.md) form, with evidence.
3. **Review.** A reviewer, as the lifecycle defines, checks the claim against named artifacts. Nothing is accepted on the claim alone.
4. **Link.** A world link under [portal](modules/portal.md) names a connected gateway. Travel alone never consumes a grant.
5. **Admit.** The destination world applies its own admission rules to the outcome of the grant consumer.

Open design questions for the gate system, each unresolved: who maintains the list of connected gateways, how a gateway's conformance claim expires or is revoked, how a world decides which gateways it trusts, and whether more than one gateway's slip can satisfy one world. The gate system needs its own proposal under the lifecycle.
