# Gateway profile conformance

**Lifecycle** Roadmap proposal (draft for Candidate Standard review)  
**Applies to** [Gateway-to-world integration profile](gateway-profile.md) `0.1.0-draft.3`  
**Builds on** [conformance](modules/conformance.md) at `0.1.0-candidate.1`  
**Baseline commit** `4309bff0a00c27efe4ad3e3386106213e8c41df2`  
**Fixture** [Simulated conformance fixture](gateway-profile-fixture/README.md)

Nothing here has been run. No implementation has executed any case. A self-assessment is a claim by the implementer. Under the [standards lifecycle](../GOVERNANCE.md), PASS needs a named test or reviewer artifact bound to the exact revision, the evaluated subject and the environment. Anything else is NOT_RUN. Passport is optional, and a world.evr world that does not accept outside slips has nothing to assess here.

## Conformance levels

A level is a claim about one issuer, one world, or both, at a named profile revision and binding. Each level includes the one before it.

| Level | Name | Adds |
| --- | --- | --- |
| G1 | Declared | Slip fields mapped by a named binding, no wallet or credential identifier in any slip, answer or world-side log, the outcome codes, the gateway configuration, and a membership check that never asks for value. |
| G2 | Admission-safe | Atomic consumption at the issuer, entry decided by the world only after a recognised authorization, one entry per authorization including on retry, no entry on a timeout or unavailable check, and durable used state. |
| G3 | Recovery-aware | Either supersession not enabled, stated with its effects, or supersession enabled with every recovery requirement. |

## Self-assessment checklist

Answer each line with PASS (naming the artifact), FAIL, or NOT_RUN. A blank line is NOT_RUN. A line that does not apply is NOT_APPLICABLE with the reason.

### G1

- [ ] A named binding maps every profile slip field to a wire field, and the wire names are the issuer's own.
- [ ] No slip, answer, error text or world-side log carries a wallet address, a credential or NFT ID, or a value derived from one.
- [ ] The signing request shown to the member cannot move value or change account state, and never asks for a payment, a transfer, a trust-line or allowance, a permission change, a seed or a key.
- [ ] The issuer origin and binding are pinned in the world's configuration, and the world reaches the issuer only over an authenticated transport.
- [ ] The binding maps its wire values to the outcome codes.
- [ ] A world treats any unrecognised deny reason as a denial.

### G2

- [ ] The issuer consumes the grant in one atomic transition and answers success only after it commits.
- [ ] Under N concurrent redemptions of one grant, exactly one consumption succeeds at the issuer and exactly one entry happens through the entry path.
- [ ] The world always sends its expected scope and its session on redemption.
- [ ] The world recognises an authorization only when the answer is a success that echoes its expected scope and the presented slip's challenge ID.
- [ ] The world records the triple of challenge ID, session and scope and marks it entered in one step that succeeds at most once, before granting entry.
- [ ] A retry that returns success for a triple already marked entered does not produce a second entry.
- [ ] After a lost answer, a retry produces at most one entry in total.
- [ ] A timeout, a transport failure, an unexpected answer or an unavailable check never admits, and a timeout or unavailable check is reported as `check-unavailable`.
- [ ] A scope or session mismatch does not consume the grant.
- [ ] Used grants stay used across restart, failover and restore.

### G3

- [ ] The gateway states whether supersession is enabled.
- [ ] If not enabled: no supersession can occur and the recovery cases are NOT_APPLICABLE with that reason.
- [ ] If enabled: an unused slip of the old wallet becomes unusable when the supersession commits and the binding's revoked value is returned.
- [ ] If enabled: a redemption that committed first stands.
- [ ] If enabled: in a race, the follow-up result matches the order in which the two commits happened.
- [ ] If enabled: an unavailable status check gives `check-unavailable` and no entry.
- [ ] If enabled: a new slip for the old wallet is denied, tested as a separate case.
- [ ] If enabled: the new holder can obtain a slip and enter.

## Fixture cases

The cases live in the [simulated fixture](gateway-profile-fixture/README.md). They can run later against a world.evr world and against the EverArcade gateway once its adapter is ready. All are NOT_RUN. The recovery cases are SIMULATED. The live pilot acceptance tests are separate and stay open.

| ID | Case | Simulated |
| --- | --- | --- |
| FX-01 | Successful entry | no |
| FX-02 | Two simultaneous redemptions: one consumption, one entry | no |
| FX-03 | Wrong action | no |
| FX-04 | Wrong world | no |
| FX-05 | Wrong session | no |
| FX-06 | Expiry at the exact boundary | no |
| FX-07 | Required status check unavailable | yes |
| FX-08 | World cannot reach or understand the redemption endpoint | no |
| FX-09 | Replay after success | no |
| FX-10 | Member not eligible | no |
| FX-11 | Supersession first, then presentation | yes |
| FX-12 | Redemption first, then supersession | yes |
| FX-13 | New slip requested by the old wallet | yes |
| FX-14 | Redemption and supersession race, follow-up matches commit order | yes |
| FX-15 | Supersession not enabled | no |
| FX-16 | No wallet or credential identifier in outputs or logs | no |
| FX-17 | Lost answer, then retry | no |

## Reporting a result

Report PASS, FAIL, NOT_RUN or NOT_APPLICABLE for each requirement and each case, per the [conformance](modules/conformance.md) module. A claim names the implementation, the profile revision, the binding, the fixture revision, the adapter's declared capabilities, the environment and the evidence. Missing evidence is NOT_RUN. A clean self-assessment is a claim and is not a certification.
