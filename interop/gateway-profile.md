# Gateway-to-world integration profile

**Lifecycle** Roadmap proposal (draft for Candidate Standard review)  
**Profile key** `gateway-to-world`  
**Revision** `0.1.0-draft.2`  
**Builds on** [passport](modules/passport.md) at `0.1.0-candidate.1`, [session](modules/session.md), [authority](modules/authority.md), [discovery](modules/discovery.md), [profiles](modules/profiles.md), [conformance](modules/conformance.md) and [privacy](modules/privacy.md)  
**Baseline commit** `4309bff0a00c27efe4ad3e3386106213e8c41df2` (the default branch when this draft was started)  
**Companions** [Passport v1 mapping](gateway-profile-passport-v1-mapping.md), [conformance levels and checklist](gateway-profile-conformance.md), [simulated conformance fixture](gateway-profile-fixture/README.md)

Nothing in this document is implemented, tested or live. Every behavior below is a proposed requirement. Every conformance result is NOT_RUN.

## Optional by design

Passport is an optional integration. A project can use world.evr on its own, with its own admission rules or none, and never touch this profile. A world adopts the profile only when it wants to accept entry slips from an outside gateway, such as a community, a guild, a DAO or a credential issuer. A gateway adopts it only when it wants any conforming world to accept its slips. Neither side needs the other, and neither side needs the rest of the interoperability corpus to use world.evr.

## Purpose

The profile fixes what any world needs in order to accept a slip from any conforming gateway: the slip fields, how the world finds and trusts the issuer, how it checks destination, action, session and expiry, how it handles an unavailable check, and which component consumes the grant. The intended result is one admission interface for every conforming gateway, so that a world integrates once and the proof type behind a gateway can change without changing the world. This is the property passport already states: ledger holding and shielded proof use one admission interface with distinct trust and privacy profiles.

The profile adds no new trust assumption to the [passport](modules/passport.md) module. Where the two differ, passport governs and the difference is a defect in this draft.

The first concrete wire binding is the Passport operator's slip format, preserved exactly as the operator defined it. See the [Passport v1 mapping](gateway-profile-passport-v1-mapping.md). The profile is written so that a second binding from another group can be added the same way.

## Roles

| Role | Responsibility | Never |
| --- | --- | --- |
| Member wallet | Held by the member. Signs one sign-in challenge in a wallet application the member already trusts. | Is never asked for a seed, a key, a payment, a transfer or a permission change. |
| Passport verifier and issuer | Issues a challenge, checks the member's eligibility under the gateway's declared rule, and issues a signed slip bound to one world, one action and one session. Holds the only link from a challenge to a wallet. | Never places a wallet address or credential ID in a slip, an outcome or a world-visible record. |
| Gateway operator | Runs the verifier and issuer, publishes the gateway configuration, names the revocation owner and the recovery authority, and names who can observe privacy-relevant records. | Does not decide a world's admission policy. |
| World or consumer | Starts a challenge for its own world and action, receives the slip, calls the redemption endpoint, and applies its own rules to the result. | Does not learn the wallet or the credential ID. Does not accept a slip for another world, action or session. |
| Entry component | The part of the world that lets a member in. It grants entry only after the redemption endpoint answers with an admit. | Never grants entry on a slip alone, on a local check alone, or on an unavailable check. |
| Grant consumer | The component that holds the authoritative grant state and performs the atomic transition from issued to used. See [Grant consumer](#grant-consumer). | Never admits before the transition commits. |
| Recovery authority | The party the operator names to decide that one membership has superseded another. Present only when the operator enables supersession. | Is not implied. A gateway that names none declares that it has no recovery. |

One organization can fill several roles. The gateway configuration says which party fills each role, so that a world can see where each trust decision sits.

## Slip fields

The semantic fields come from the passport module. Each binding states the wire names. The profile fixes the meaning, and a binding must not change it.

| Semantic field | Meaning | Rule |
| --- | --- | --- |
| profile revision | Which revision of this profile the issuer follows. | A world pins the revisions it accepts in its configuration. A binding may carry it on the slip or leave it to configuration. |
| issuer | The party whose key signs the slip and whose redemption endpoint answers. | A world pins the issuers it trusts. A slip from an unpinned issuer is not accepted. |
| world | The one world the slip admits. | A label shared by two worlds is not a valid world. |
| action | The one action in that world the slip admits. | |
| challenge ID | The identifier the issuer generated for the sign-in. Lets a world correlate its request with the slip. | Random and unique. Never part of the wallet signing request. |
| single-use grant ID | The identifier consumed at the grant consumer. | A binding may use one value for both the challenge ID and the grant ID. The binding must say so. |
| expiry | The absolute time after which the slip is unusable. | Expired when now is at or after this value, by the clock of the grant consumer. |
| issued time | When the slip was issued. | Optional for a world. |
| proof type | How eligibility was shown. | The binding names its values. A world refuses a value it does not support. |
| session | The world's own session the slip is bound to. | Sent by the world, not carried on the slip unless the binding says so. A bearer slip, usable from any session, must be declared by the issuer, and a world may refuse it. |
| signature | The issuer's signature over the other slip fields. | Checked by the redemption endpoint. A world that redeems online needs no local check. |

Rules for every slip:

1. The slip carries no wallet address, no credential or NFT ID, and no value from which either can be derived by the world.
2. Outcome codes, error text and world-side logs carry the same restriction.
3. The expiry is short. The operator declares the lifetime in the gateway configuration. A world may require a shorter one.
4. A slip is bound to its world and action. The grant consumer refuses any other.
5. A presented slip is always an admit slip. A slip with any other result is invalid.

## Accepting a slip

An implementer of a world needs these five things, in this order.

### 1. Discovery of the profile revision and the redemption endpoint

The world needs an issuer origin, the redemption endpoint of that issuer, and the profile revision the issuer follows.

- **Pilot and first binding.** The world operator configures the issuer origin and the revision by hand. The Passport v1 operator build has no discovery document and no version signal at run time. The mapping lists this as a gap pending operator confirmation.
- **Intended.** A gateway publishes a signed descriptor through [discovery](modules/discovery.md) that carries the revisions it supports, the redemption endpoint, the proof types, the declared slip lifetime, whether slips are session-bound, the recovery setting, and its conformance claim. A world resolves the highest shared revision before any irreversible action, as the [profiles](modules/profiles.md) module requires. This descriptor is PROPOSED and is not provided by the first binding.

A world that finds an unknown major revision or a required extension it does not support refuses with `unsupported`. It does not guess.

### 2. Trust in the issuer

- The world operator pins each issuer it accepts. The pin is the issuer origin, reached over an authenticated transport.
- The redemption endpoint verifies the slip signature against the issuer key. The world does not need the key, the signed bytes or a signature library to accept a slip online.
- A world that wants to pre-check a signature locally can do so only after a binding publishes the signed bytes. A local check never replaces redemption.
- Which worlds an issuer will answer is the issuer's rule. The Passport v1 mapping lists door authentication as pending operator confirmation.

### 3. Checks on destination, action, session and expiry

The world sends the redemption endpoint the slip, the scope it expects and the session it bound. The scope must be sent. A request without it can skip the destination check in the first binding, so a world must always send it.

| Check | Where it runs | Result on failure |
| --- | --- | --- |
| World and action equal the world's own | Redemption endpoint, against the world's expected scope and the recorded scope | `scope-mismatch` |
| Session equals the session the world bound | Redemption endpoint | `scope-mismatch` |
| Expiry | Redemption endpoint, at the exact boundary, by the issuer's clock | `expired` |
| Grant state | Redemption endpoint | `used` or `revoked` |
| Slip well-formed and signature valid | Redemption endpoint | `invalid` |

A world may read `expires_at` to avoid a pointless call or to show a countdown. The redemption answer is authoritative.

### 4. Admit rule

The world admits only when the redemption answer is an admit that echoes the scope the world expects and the challenge ID of the slip. Anything else is a denial.

### 5. Unavailable check

If the redemption endpoint cannot be reached, times out, answers with a non-success status, answers with something that is not the documented shape, or answers `check-unavailable`, the world denies entry and reports `check-unavailable`. It never reports `not-eligible` for an unavailable check. A retry after a lost answer may return `used`, because the grant may already have been consumed. The member then asks for a new slip. The world never treats a lost answer as an admit.

## Membership checks never ask for value

A membership or eligibility check must never request a payment, a token transfer, a trust-line or allowance, a change of account settings or permissions, or a seed or key. The signing request shown to the member must be a sign-in challenge that cannot move value or change account state. A gateway that needs a payment for membership handles it in a separate flow that is not part of the check. A conformance review inspects the signing request content. Where a test build uses a placeholder signing payload, the placeholder is listed as an open item and must be replaced before any claim.

## Grant consumer

The grant consumer is the component that holds the authoritative grant state and performs the atomic transition. Atomic redemption belongs there, because that is the component that decides whether a grant is spent. A user interface or a world that does not hold the grant state cannot make single use true by itself.

In one atomic transition the grant consumer must:

1. check the signature, the profile revision and the proof type;
2. check the session binding and the world and action;
3. check that the grant is `issued` and not expired;
4. check recovery state, when the gateway has supersession enabled;
5. change the grant from `issued` to `used`.

The entry component grants entry only after the transition commits and the admit is returned.

- Exactly one of any number of concurrent redemptions of one grant is admitted. The others receive `used`.
- A retry never produces a second entry. Whether a retry returns the original outcome or `used` is binding-specific, and a world treats either as no new entry.
- A used grant stays used across restart, failover and restore. A restore from older state must not reopen a used or revoked grant. If current state cannot be established, the consumer fails closed with `check-unavailable`.
- An unavailable state source never admits.

### Grant consumer for the first pilot

In the Passport v1 binding the grant state lives in the issuer's slip registry, and the atomic transition is the redemption transaction behind the redemption endpoint. That is the grant consumer. The one-winner test must run against it.

The EverArcade world-side prototype is the pilot's entry component, on this condition: entry is decided in the prototype, the prototype calls the redemption endpoint synchronously before every entry, sends its own scope and session, and grants entry only on an admit. If that condition holds, the one-winner case in the fixture runs through the prototype's entry path against the redemption endpoint, and the prototype is also where the world-side unavailable-check cases run. If the prototype instead keeps its own grant state, that is a different arrangement, a world-hosted grant consumer. The first binding does not define it, and it needs the operator's agreement before it is claimed.

## Outcome codes

A conforming gateway and world use these values. A binding maps its wire values to them without renaming its wire values.

| Code | Meaning |
| --- | --- |
| `admit` | The grant was consumed and entry is authorized. |
| `invalid` | The slip or challenge is malformed, has a bad signature, has no matching record, or is unknown. |
| `unsupported` | The profile major revision, a required extension or the proof type is not supported. |
| `scope-mismatch` | The slip is for another world, action or session. |
| `expired` | The slip or challenge is past its expiry. At the exact expiry time it is expired. |
| `check-unavailable` | A state source needed for the decision could not be reached, or gave an ambiguous or incomplete answer. The check did not run to a decision. |
| `used` | The grant was already consumed, including the losing side of a concurrent redemption. |
| `revoked` | The slip was revoked and is no longer usable. When supersession is enabled, an unused slip of a superseded holder is revoked. |
| `not-eligible` | The check ran to a decision and the member is not eligible. |
| `superseded` | Optional refinement of `revoked`. A gateway returns it only if it states that the response specifically means membership supersession. |

Rules:

- `not-eligible` is the only eligibility denial a world receives. Reasons such as the wrong credential issuer, no holding, or a superseded old wallet stay inside the gateway as internal diagnostics.
- An incomplete or failed lookup is `check-unavailable`, never `not-eligible`.
- `scope-mismatch` goes only to an authenticated world and never discloses whether another world's grant exists.
- Upstream error text never appears in an outcome.
- A binding states its own order of precedence when more than one failure applies. The profile does not fix one. Vectors in the fixture each use a single failure.
- A world may present these codes in its own words.

## Recovery and supersession

Recovery is optional and conditional on the operator enabling it. A gateway declares one of:

- `recovery: none`. The gateway does not move a membership to a new wallet, no supersession record can exist, `revoked` is not returned for supersession, and the recovery cases are NOT_APPLICABLE. A gateway in this setting may still revoke slips for other declared reasons.
- `recovery: supersession`. The operator has enabled it and a named recovery authority can commit a record that one membership is superseded by another.

When the operator has enabled supersession:

1. **Unused old slip.** An unused slip issued to the old holder becomes unusable at the moment the supersession commits. The grant consumer returns `revoked` for it, even though the slip has not reached its expiry and its signature is valid.
2. **Redeemed first stands.** A redemption that committed before the supersession stands. The supersession does not reverse an entry that already committed. What the world does with a session already admitted is the world's own policy.
3. **Race.** A redemption and a supersession are serialized by the grant consumer. Whichever commits first decides. There is never an entry after the supersession commits.
4. **Required status check unavailable.** The redemption needs an online read of the recovery state. If that read is unavailable, the grant consumer returns `check-unavailable` and entry is denied.
5. **Separate case: new slip for the old holder.** Denying the old holder a new slip answers a different question and is not the same case as items 1 to 4. The old holder is denied even while still holding the original credential. The world receives `not-eligible`, because the superseded state is an internal diagnostic.
6. **New holder passes** once the supersession commits.
7. **Issuance in progress** for the old holder when the supersession commits yields no usable slip.
8. **Records.** The supersession record is exempt from the short retention of wallet-linked records and holds no record of world visits.

> **PROPOSED. Needs operator approval before it is treated as a rule. Not tested and not implemented.** Items 1 to 4 are the proposed answer for an unexpired slip issued to the old wallet before an approved reissue. They apply only when the operator enables supersession.

The alternative that lets an unused old slip ride to its expiry is possible only when the grant consumer does not read recovery state at redemption. Its window equals the declared slip lifetime. This draft does not propose it. A gateway that wants it must declare it, and it cannot claim level G3.

## Versioning

- The profile revision has the form `major.minor.patch` with a suffix while it is a draft or candidate.
- A new required field, a changed meaning or a changed outcome code is a major change. A new optional field or a new optional outcome code is a minor change.
- A world refuses an unknown major revision and an unknown required extension with `unsupported`.
- A binding is versioned separately from the profile. The first binding is `passport-v1`.
- A versioned interface description, with example slips and outcomes, is a deliverable of each revision. An operator approves the examples before a world maps them. Approval status is recorded next to each example.

## Gateway configuration

A gateway records the following for worlds, by hand for the first binding and by a signed descriptor later.

- Profile revisions and binding names supported, and proof types supported.
- The issuer origin and the redemption endpoint.
- The role table above, filled in for this gateway.
- The declared slip lifetime and whether slips are session-bound.
- `recovery: none` or `recovery: supersession`, with the recovery authority named when present.
- The revocation owner and the parties that can observe privacy-relevant records.
- Retention for records that link a challenge to a wallet.
- The conformance claim with its level, suite revision and evidence references, in the form the [conformance](modules/conformance.md) module defines.

## Privacy and retention

- The link from a challenge to a wallet stays inside the issuer.
- Records that join a challenge to a wallet are kept for a declared short period and then removed. Limits the operator does not control, such as a hosting provider's point-in-time recovery, are stated as limits on that claim.
- World-side records, outcomes and logs are inspected for wallet and credential identifiers as part of conformance.
- The shielded variant states which parties are shielded from which data.

## Relationship to existing modules

| Module | How this profile uses it |
| --- | --- |
| [passport](modules/passport.md) | Supplies the contract. This profile fixes names, outcomes, atomicity and recovery. |
| [session](modules/session.md) | Supplies the join session to which a slip is bound. |
| [authority](modules/authority.md) | Supplies key validity, rotation and revocation for the issuer key. |
| [discovery](modules/discovery.md) | Intended carrier of the gateway descriptor. |
| [profiles](modules/profiles.md) | Carries version negotiation and the fail-closed rule for unknown required features. |
| [conformance](modules/conformance.md) | Carries claims in PASS, FAIL and NOT_RUN form. |
| [privacy](modules/privacy.md) | Carries data classes, retention and observer disclosure. |
| [portal](modules/portal.md) | A world link can name a gateway. Travel alone never consumes a grant. |
| [admission-commerce](modules/admission-commerce.md) | Paid admission is a different flow. A membership check never starts a payment. |

## Open items

| Item | Status |
| --- | --- |
| Operator approval of the proposed recovery answer, and of the Passport v1 mapping as a public document | Pending. Needs the operator of the first pilot gateway. |
| Whether the redemption response exposes `superseded` or keeps `revoked` only | Pending operator confirmation. The first binding keeps `revoked`. |
| Discovery document and run-time version signal for the first binding | Open. The operator build has neither. |
| Door authentication at the redemption endpoint | Pending operator confirmation. |
| Whether the scope field is required at redemption in the first binding | Pending operator confirmation. This profile requires a world to send it. |
| Retry after a lost answer: original outcome or `used` | Pending operator confirmation. Two private texts differ. |
| Order of precedence when more than one failure applies | Pending operator confirmation. Two private texts differ. |
| Signed bytes and protocol constant for local signature checks | Not published. Two private texts differ. |
| Placeholder signing payload in the test build | Open. Must be replaced by a sign-in only request before any claim. |
| Conformance fixture: no case has been executed | NOT_RUN. |
| Independent producer and consumer implementations | NOT_RUN. |
| Lifecycle decision for this profile | Pending review under the [standards lifecycle](../GOVERNANCE.md). |
