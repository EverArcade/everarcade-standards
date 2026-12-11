# Gateway profile conformance

**Lifecycle** Roadmap proposal (draft for Candidate Standard review)  
**Applies to** [Gateway-to-world integration profile](gateway-profile.md) `0.1.0-draft.2`  
**Builds on** [conformance](modules/conformance.md) at `0.1.0-candidate.1`  
**Baseline commit** `4309bff0a00c27efe4ad3e3386106213e8c41df2`  
**Fixture** [Simulated conformance fixture](gateway-profile-fixture/README.md)

Nothing here has been run. No implementation has executed any case. A self-assessment is a claim by the implementer. Under the [standards lifecycle](../GOVERNANCE.md), PASS needs a named test or reviewer artifact bound to the exact revision, the evaluated subject and the environment. Anything else is NOT_RUN. Passport is optional, and a world that does not use a gateway has nothing to assess here.

## Conformance levels

A level is a claim about one gateway, one world, or both, at a named profile revision. Each level includes the one before it.

| Level | Name | Adds |
| --- | --- | --- |
| G1 | Declared | Slip fields mapped to the profile by a named binding, no wallet or credential identifier in any slip or outcome, the outcome codes, the gateway configuration, and a membership check that never asks for value. |
| G2 | Admission-safe | Atomic single-use redemption at the grant consumer, a world that admits only on an admit answer, `check-unavailable` and denied entry whenever the check cannot complete, and used state that survives restart and restore. |
| G3 | Recovery-aware | Either `recovery: none` declared with its effects, or `recovery: supersession` with every recovery requirement, enabled by the operator. |
| G4 | Gate-ready | G3 plus a signed descriptor published through discovery, a conformance claim in the conformance module form, a named revocation owner, named privacy observers, and independent producer and consumer evidence. |

G4 is the level that a later connection of many gateways would rely on. See [Joining the gate system](#joining-the-gate-system-intended).

## Self-assessment checklist

Answer each line with PASS (naming the artifact), FAIL, or NOT_RUN. A blank line is NOT_RUN. A line that does not apply to your configuration is NOT_APPLICABLE, with the reason.

### G1

- [ ] A named binding maps every profile slip field to a wire field, and the wire names are published unchanged by the issuer.
- [ ] The signature covers the other fields, and the redemption endpoint checks it.
- [ ] No slip, outcome, error text or world-side log carries a wallet address, a credential or NFT ID, or a value derived from one.
- [ ] The signing request shown to the member is a sign-in challenge that cannot move value or change account state. It names the issuer's exact domain. It never asks for a payment, a transfer, a trust-line or allowance, a permission change, a seed or a key.
- [ ] The identifier a world sees never enters the wallet signing request.
- [ ] The slip lifetime is short and declared, and now at or after expiry is expired.
- [ ] The outcome codes are returned with the stated meanings, and the binding maps its wire values to them.
- [ ] An incomplete or failed lookup is `check-unavailable`, never `not-eligible`.
- [ ] `scope-mismatch` goes only to an authenticated world and never discloses another world's grant.
- [ ] An unknown major revision, required extension or proof type is refused with `unsupported`.
- [ ] The gateway configuration fills in every role and states the retention of records that link a challenge to a wallet.

### G2

- [ ] The component that consumes the grant is named, and it performs the checks and the change from issued to used in one atomic transition.
- [ ] A world sends its own expected scope and its own session on every redemption.
- [ ] A world grants entry only after an admit that echoes the expected scope and the slip's challenge identifier.
- [ ] A world denies entry and reports `check-unavailable` when the endpoint is unreachable, times out, answers with a non-success status, answers in an unexpected shape, or answers `check-unavailable`.
- [ ] Under N concurrent redemptions of one grant, exactly one is admitted and the rest receive `used`.
- [ ] A retry never produces a second entry.
- [ ] A scope or session mismatch does not spend the grant.
- [ ] Used grants stay used after restart, failover and restore.
- [ ] The one-winner case runs against the grant consumer through the entry path of the world, not only through a user interface or the issuer's issuance path.

### G3

- [ ] The configuration declares `recovery: none` or `recovery: supersession`, and supersession is enabled only by the operator.
- [ ] If `none`: no supersession can happen, `revoked` is not returned for supersession, and the recovery cases are NOT_APPLICABLE with the reason given.
- [ ] If `supersession`: an unused slip of the old holder becomes unusable when the supersession commits, and `revoked` is returned.
- [ ] If `supersession`: a redemption that committed first stands.
- [ ] If `supersession`: a redemption and a supersession are serialized, with no entry after the supersession commits.
- [ ] If `supersession`: when the required online status check is unavailable, the answer is `check-unavailable` and entry is denied.
- [ ] If `supersession`: a new slip requested by the old holder is denied, tested as a separate case from the unused old slip.
- [ ] If `supersession`: the new holder can obtain a slip and enter.
- [ ] If `supersession`: an issuance in progress when the supersession commits yields no usable slip.
- [ ] If `supersession`: a restore from older state does not give a superseded holder a fresh slip.
- [ ] `superseded` is exposed to a world only if the operator has stated that the response specifically means membership supersession. Otherwise `revoked` is returned.

### G4

- [ ] The descriptor is signed and published through discovery, and two independent registries resolve it.
- [ ] A conformance claim names the profile revision, the binding, the implementation and artifact digests, the fixture revision, the environment, and PASS, FAIL, NOT_RUN or NOT_APPLICABLE per case.
- [ ] A revocation owner and the parties that can observe privacy-relevant records are named.
- [ ] An independent world and an independent gateway each ran the fixture against the other, with evidence references.
- [ ] A scan of world-side schemas, records and logs for wallet and credential identifiers is attached.

## Fixture cases

The cases live in the [simulated fixture](gateway-profile-fixture/README.md). They run later against a world.evr world and against the EverArcade gateway once its adapter is ready. All are NOT_RUN. The supersession cases are SIMULATED.

| ID | Case | Simulated |
| --- | --- | --- |
| FX-01 | Successful entry | no |
| FX-02 | Two simultaneous redemptions, exactly one winner | no |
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
| FX-14 | Redemption and supersession at the same time | yes |
| FX-15 | No-recovery configuration | no |
| FX-16 | No wallet or credential identifier in outputs or logs | no |

The recovery answer behind FX-11 to FX-14 is PROPOSED and has no standing until the operator approves it and enables supersession. The live pilot acceptance tests are separate and stay open.

## Reporting a result

Report PASS, FAIL, NOT_RUN or NOT_APPLICABLE for each requirement and each case, per the [conformance](modules/conformance.md) module. A claim names the implementation, the profile revision, the binding, the fixture revision, the environment and the evidence. Missing evidence is NOT_RUN. A clean self-assessment is a claim and is not a certification.

## Joining the gate system (intended)

This section describes an intended path. The repository does not yet define a gate system, and nothing below is implemented, scheduled or promised.

The intention is that gateways at G4 can later be connected through one shared gate system, so that a member of any connected gateway can be admitted to any connected world under that world's own rules. The existing modules already supply the building blocks:

1. **Advertise.** The gateway publishes its signed descriptor through [discovery](modules/discovery.md).
2. **Claim.** The gateway attaches a G4 conformance claim in the [conformance](modules/conformance.md) form, with evidence.
3. **Review.** A reviewer, as the lifecycle defines, checks the claim against named artifacts. Nothing is accepted on the claim alone.
4. **Link.** A world link under [portal](modules/portal.md) names a connected gateway. Travel alone never consumes a grant.
5. **Admit.** The destination world applies its own admission rules to the answer of the grant consumer.

Open design questions for the gate system, each unresolved: who maintains the list of connected gateways, how a gateway's conformance claim expires or is revoked, how a world decides which gateways it trusts, and whether more than one gateway's slip can satisfy one world. The gate system needs its own proposal under the lifecycle. Joining is never required to use world.evr.
