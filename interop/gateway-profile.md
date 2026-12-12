# Gateway-to-world integration profile

**Lifecycle** Roadmap proposal (draft for Candidate Standard review)  
**Profile key** `gateway-to-world`  
**Revision** `0.1.0-draft.4`  
**Builds on** [passport](modules/passport.md) at `0.1.0-candidate.1`, [session](modules/session.md), [authority](modules/authority.md), [profiles](modules/profiles.md), [conformance](modules/conformance.md) and [privacy](modules/privacy.md)  
**Baseline commit** `4309bff0a00c27efe4ad3e3386106213e8c41df2` (the default branch when this draft was started)  
**Companions** [Passport v1 mapping](gateway-profile-passport-v1-mapping.md), [conformance levels and checklist](gateway-profile-conformance.md), [simulated conformance fixture](gateway-profile-fixture/README.md)

Nothing in this document is implemented, tested or live. Every behavior below is a proposed requirement. Every conformance result is NOT_RUN. Items that the first gateway operator has not confirmed are listed only in [Open items](#open-items-not-normative) and are not part of the implementer instructions.

## Optional and reusable

Passport is an optional integration. world.evr works without it. A project can use world.evr with its own admission rules, or none, and never touch this profile. A world adopts the profile only when it wants to accept entry slips from an outside gateway. A gateway adopts it only when it wants any conforming world to accept its slips.

The profile is reusable. Any group that runs a membership or eligibility source, such as a community, a guild, a DAO or a credential issuer, can implement the gateway side. Any world can implement the world side. The Commons is the first integration. The Passport operator's slip is the first concrete mapping, and its wire field names are kept exactly. See the [Passport v1 mapping](gateway-profile-passport-v1-mapping.md).

The profile adds no new trust assumption to the [passport](modules/passport.md) module. Where the two differ, passport governs and the difference is a defect in this draft.

## Roles

| Role | Responsibility |
| --- | --- |
| Member wallet | Held by the member. Signs one sign-in challenge in a wallet application the member already trusts. Is never asked for a seed, a key, a payment, a transfer or a permission change. |
| Issuer | Issues a challenge, checks eligibility under the gateway's declared rule, issues a signed slip bound to one world, one action and one session, and atomically consumes the grant at redemption. Holds the only link from a challenge to a wallet. |
| Gateway operator | Runs the issuer and states its configuration for worlds: the issuer origin, the redemption endpoint, the binding, the slip lifetime, the recovery setting, the revocation owner, the recovery authority when present, and who can observe privacy-relevant records. |
| World | Starts a challenge for its own world and action, receives the slip, redeems it online, and applies its own rules to the result. Never learns the wallet or the credential ID. |
| Entry component | The part of the world that lets a member in. Decides entry only after a successful online redemption, as set out below. |

One organization can fill several roles. The gateway configuration says which party fills each role.

## Slip fields

The semantic fields come from the passport module. A binding states the wire names, and the profile does not rename them.

| Semantic field | Meaning |
| --- | --- |
| issuer | The party whose key signs the slip and whose redemption endpoint answers. |
| world and action | The one world and the one action the slip admits. |
| challenge ID | The identifier the issuer generated for the sign-in. |
| single-use grant ID | The identifier the issuer consumes at redemption. A binding may use one value for both IDs and must say so. |
| expiry | The time at and after which the slip is unusable, by the issuer's clock. |
| issued time | When the slip was issued. |
| proof type | How eligibility was shown. |
| signature | The issuer's signature over the slip. Checked by the issuer at redemption. |
| session | The world's own session the slip is bound to. Sent by the world on its requests. |

Every slip, outcome, error text and world-side log is free of wallet addresses, credential or NFT IDs, and values from which either can be derived.

## Implementer instructions

**Status: PROPOSED PILOT FLOW.** Until the Passport operator confirms the open items, the World steps below, and their application to the Passport binding in the [mapping](gateway-profile-passport-v1-mapping.md), are a proposed flow for the first pilot. They are not a settled standard. They hold under every open item listed later.

### World

1. **Configuration.** The world operator pins each issuer it accepts, by issuer origin, and the binding it accepts for that issuer. A slip from an unpinned issuer is not accepted. The world reaches the issuer only over an authenticated transport to the pinned origin.
2. **Start.** The world starts a challenge for its own expected scope, meaning its own world and action, and its own session identifier. It keeps both.
3. **Redeem online.** When a member presents a slip, the world sends the slip, its own expected scope and its own session identifier to the issuer's redemption endpoint. It always sends the expected scope. It never admits on a slip alone or on a local check alone.
4. **Recognise an authorization.** The world treats an answer as an authorization only when all of these hold: the answer is a success answer of the binding; it echoes exactly the scope the world expects; and it echoes the challenge ID of the slip the world presented. The authorization is identified by the triple of challenge ID, session identifier and expected scope.
5. **One entry per authorization.** Before granting entry, the world records the triple locally and marks it entered, in one local step that succeeds at most once per triple. If the triple is already marked entered, the world refuses a second entry, even when the issuer returns success again on a retry. Entry is granted only after the mark succeeds.
6. **Never admit on failure.** A timeout, a transport failure, a non-success status, an answer that is not of the documented shape, an unknown result, or any denial means no entry. A timeout or an unavailable check reports `check-unavailable`. It is never reported as an eligibility denial.
7. **After a lost answer.** If an answer was lost, the world may retry the same redemption. It grants entry only if the retry produces an authorization under step 4 for a triple not yet marked entered. Any other result means no entry, and the member asks for a new slip.
8. **Unknown values.** A deny reason the world does not recognise is a denial. An unknown major revision or a required extension the world does not support is refused with `unsupported`.

### Issuer

1. **Atomic consumption.** The issuer consumes the grant in one atomic transition from issued to used. Within that transition it checks the slip shape and signature, the session binding, the scope against the recorded scope and against the world's expected scope when sent, the grant state, the recovery state when supersession is enabled, and expiry at the exact boundary. It answers success only after the transition commits.
2. **One winner.** Of any number of concurrent redemptions of one grant, exactly one consumes it. The others are denied.
3. **No second consumption.** A retry never consumes the grant again.
4. **Mismatch does not spend.** A scope or session mismatch does not consume the grant.
5. **Durable state.** A used or revoked grant stays so across restart, failover and restore. If current state cannot be established, the issuer denies with its unavailable reason.
6. **Fail closed.** If a state source needed for the decision is unavailable, the issuer denies with its unavailable reason and does not consume the grant.
7. **Never ask for value.** A membership or eligibility check never requests a payment, a token transfer, a trust-line or allowance, a change of account settings or permissions, a seed or a key. The signing request shown to the member is a sign-in request that cannot move value or change account state.
8. **Eligibility detail stays inside.** A world receives a single eligibility denial. Reasons such as no holding, a wrong credential issuer or a superseded wallet stay internal.

## Outcome codes

A binding maps its wire values to these codes without renaming its wire values. A world may show them in its own words.

| Code | Meaning |
| --- | --- |
| `admit` | The grant was consumed and the answer authorizes entry under World step 4. |
| `invalid` | The slip or challenge is malformed, has a bad signature, has no matching record, or is unknown. |
| `unsupported` | The revision, a required extension or the proof type is not supported. |
| `scope-mismatch` | The slip is for another world, action or session. |
| `expired` | The slip or challenge is past its expiry. |
| `check-unavailable` | The check could not run to a decision, including a timeout or an unavailable state source. |
| `used` | The grant was already consumed. |
| `revoked` | The slip was revoked and is no longer usable. |
| `not-eligible` | The check ran to a decision and the member is not eligible. |

A world does not rely on any order among denials. It denies on all of them.

## Recovery and supersession

Recovery is conditional on the gateway operator enabling supersession. A gateway states one of two settings.

- **Supersession not enabled.** No membership is moved to a new wallet and no supersession can occur. The recovery behavior below does not apply.
- **Supersession enabled.** A named recovery authority can commit a record that one membership is superseded by another.

When supersession is enabled:

1. An unused slip issued to the old wallet becomes unusable when the supersession commits, even before its expiry. The answer maps to `revoked`, and there is no entry.
2. A redemption that committed before the supersession stands. A later presentation of that slip cannot produce a second entry. The exact response to that later presentation is OPEN, pending the operator (OPEN-5).
3. A redemption and a supersession are serialized by the issuer. Whichever commits first decides. There is never an authorization after the supersession commits.
4. If the online status check that the redemption needs is unavailable, the answer is `check-unavailable` and entry is denied.
5. Denying the old wallet a new slip is a separate case from items 1 to 4. The world receives `not-eligible`.
6. The new holder can obtain a slip and enter.
7. An issuance for the old wallet that is still in progress when the supersession commits yields no usable slip.

> **PROPOSED. Needs operator approval. Not tested and not implemented.** Recovery behavior stays SIMULATED in the fixture while the live reissue policy is unresolved.

## Versioning

- The profile revision has the form `major.minor.patch` with a suffix while it is a draft or candidate.
- A new required field, a changed meaning or a changed outcome code is a major change. A new optional field or outcome code is a minor change.
- A binding is versioned separately from the profile. The first binding is `passport-v1`.
- Each revision of a binding comes with example slips and answers that the gateway operator approves before worlds map them. Approval status is recorded next to each example.

## Privacy and retention

- The link from a challenge to a wallet stays inside the issuer.
- Records that join a challenge to a wallet are kept for a period the operator states and then removed. Limits the operator does not control are stated as limits on that claim.
- World-side records, answers and logs are inspected for wallet and credential identifiers as part of conformance.

## Relationship to existing modules

| Module | How this profile uses it |
| --- | --- |
| [passport](modules/passport.md) | Supplies the contract. This profile fixes names, outcomes, consumption, entry and recovery. |
| [session](modules/session.md) | Supplies the session to which a slip is bound. |
| [authority](modules/authority.md) | Supplies key validity, rotation and revocation for the issuer key. |
| [profiles](modules/profiles.md) | Supplies the fail-closed rule for unknown required features. |
| [conformance](modules/conformance.md) | Carries claims in PASS, FAIL and NOT_RUN form. |
| [privacy](modules/privacy.md) | Carries data classes, retention and observer disclosure. |
| [admission-commerce](modules/admission-commerce.md) | Paid admission is a different flow. A membership check never starts a payment. |

## Open items (not normative)

Nothing in this section is an implementer instruction. Each item is OPEN until the first gateway operator confirms it, and the instructions above are written to hold whichever way it is settled.

| ID | Item | State |
| --- | --- | --- |
| OPEN-1 | Publication of the Passport v1 wire details in this profile and its mapping | OPEN. Needs the operator's approval. |
| OPEN-2 | Protocol string inside the signed bytes | OPEN. The operator's texts differ. Not needed by a world that redeems online. |
| OPEN-3 | Order of the signed fields | OPEN. The operator's texts differ. Not needed by a world that redeems online. |
| OPEN-4 | Precedence among denials when several apply | OPEN. The operator's texts differ. A world does not rely on it. |
| OPEN-5 | Retry outcome after a lost answer: the original success, or `used` | OPEN. The operator's texts differ. World steps 5 and 7 hold either way. |
| OPEN-6 | How the issuer authenticates or authorizes the calling world | OPEN. |
| OPEN-7 | Whether the issuer requires the expected scope before consuming a grant | OPEN. A world always sends it. |
| OPEN-8 | Whether `superseded` is ever exposed to a world, and only if it specifically means membership supersession | OPEN. The first binding keeps `slip-revoked`. |
| OPEN-9 | Whether a world identifier may contain a colon, which decides how a scope splits into world and action | OPEN. A world compares the whole scope text and does not split it. |
| OPEN-10 | The proposed recovery behavior, and whether the operator enables supersession at all | OPEN. Recovery stays simulated. |
| OPEN-11 | A discovery document and a run-time version signal for the first binding | OPEN. A world uses configuration. |
| OPEN-12 | **LIVE-PILOT PREREQUISITE.** Replacing the test build's signing payload with a sign-in request that cannot move value or change account state | OPEN. Required before the live pilot. |
| OPEN-13 | Execution of the conformance fixture against a world.evr world and the EverArcade gateway | NOT_RUN. |
| OPEN-14 | Lifecycle decision for this profile | Pending review under the [standards lifecycle](../GOVERNANCE.md). |
