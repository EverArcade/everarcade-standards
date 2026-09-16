# Governed Reviewer Designation and Seed Enrollment Primitive

**CANDIDATE — NOT ACCEPTED**

EVL-REVIEWER-DESIGNATION-AND-SEED-ENROLLMENT-0001 / 0.1.0-candidate

## Normative rules

### R01 Candidate boundary

This primitive MUST remain CANDIDATE — NOT ACCEPTED. It MUST NOT admit real enrollment until its exact edition, schemas, order bridge and authority model are constitutionally accepted. Test fixtures MUST NOT be treated as governance. No real reviewer is required to evaluate this design.

Basis: P02/P07; proposed integration

### R02 Scope and non-authority

The primitive MUST govern only present Q1 authority-evidence review for the exact 38b candidate and 27-object rederivation campaign. Identity registration MUST grant no role. Enrollment MUST grant only verifier identity/lane and evidence/report production, not standards ACCEPT/REJECT, authority delegation, formation, state mutation, publication, promotion or qualification-verdict authority. Those actions MUST require separate existing grants and MUST NOT be obtained by composing enrollment with identity.

Basis: P01/P16/P18

### R03 Eligibility

Eligibility MUST return INELIGIBLE on a proven prohibited conflict or operator control of the reviewer private credential; otherwise EVIDENCE_INCOMPLETE if any required immutable identity, role/principal inventory, independence evidence, reviewer-controlled credential proof, exact scope or obtainable bootstrap input is missing, unverified or contradictory; otherwise ELIGIBLE. No override or manual trust flag is permitted. Eligibility does not designate or enroll.

Basis: P03/P16/P24/P25; proposed objective evidence contract

### R04 Independence dimensions

Reviewer actor, registered key where present and controlling principal MUST differ from candidate/source creator or mutator, formation signer, qualifier, publisher and promoter for the reviewed subject. For this prospective Q1 profile, a reviewer MUST NOT assess their own authority issuance/delegation or policy construction/acceptance; corresponding actor/key/principal conflicts MUST reject. Prior reviewer-result reuse MUST be absent where this lane requires isolated results. Organization, account, host, session and lane MUST be recorded; organization equality alone MUST NOT reject unless the accepted campaign profile requires organization separation. A fresh session with a bound input manifest MUST be used. Shared hosts/accounts require an isolation/access-control attestation and cannot substitute for actor/principal independence. Unknown controlling principals MUST yield EVIDENCE_INCOMPLETE.

Basis: P24/P25; added prospective Q1 self-review/isolation restrictions require extension

### R05 Evidence contract

Each independence dimension MUST bind the requirement, immutable source objects, accountable signed issuer, complete covered subject/roles/order range, evaluation algorithm, result and limitations. Required sources include admitted actor/key/control-principal bindings, complete governed role inventory with signed completeness attestation, signed grants and transactions, source commit graph and identified mutation actors, qualification/publication/promotion records, policy authors/acceptors, lane-result provenance, organization/account/session isolation attestations and reviewer credential-control proof. Empty search results or absence of commits MUST NOT prove absence of involvement. Contradictory records MUST deny reliance; an independent assessor may attest bounded facts but cannot override a conflict. All assertion signatures and issuer authority MUST be verified.

Basis: P05/P16/P24/P25; proposed evidence format

### R06 Reviewer identity

everarcade.reviewer-identity.v1 MUST bind a stable actor, controlling principal, optional organization, identity type, registered public credential reference, creation/effective order and explicit no historical participation. Public credential availability and proof of possession MUST precede designation. Authority registry and actor registry MUST remain distinct. Identity creation MUST NOT itself appoint a reviewer.

Basis: P16/P27

### R07 Designation

A DESIGNATED reviewer MUST first be ELIGIBLE for the exact finite candidate/lane/profile/campaign scope. A competent Reviewer Provisioning Authority (RPA) MUST sign an immutable designation binding identity, independence manifest, predecessor and current order. The record MUST be canonically discoverable; designation alone MUST NOT satisfy seed enrollment. Revocation or replacement MUST use explicit signed successor events.

Basis: P03/P08; proposed RPA power

### R08 Seed enrollment

SEED_ENROLLED MUST bind an effective designation, identical reviewer/credential/scope, accepted bootstrap profile, approving RPA, independent provisioner, recipient receipt and exact seed commitments. The recipient MUST acknowledge the exact seed digest using its registered reviewer-controlled key. Enrollment MUST follow designation in the accepted order domain and MUST be signed by the scoped RPA. The canonical target MUST match the accepted profile. It MUST carry NO_HISTORICAL_BACKDATING and the exact non-authority contract.

Basis: P03/P19/P21/P27; proposed record

### R09 Activation

ACTIVE_REVIEWER MUST be derived only from a separately signed activation binding identity, designation, seed enrollment, current independence manifest, successful clean bootstrap receipt, exact scope and current key. All required records MUST be published and independently read back. A revoked, suspended, expired or superseded record/key or unresolved conflict MUST prevent activation. Enrollment alone MUST NOT activate.

Basis: P05/P06/P21; proposed separate activation

### R10 Authority model

The constitutional extension MUST authorize Governance Root to appoint an RPA by exact signed scoped grant and registry activation; this candidate MUST NOT appoint one. RPA powers MUST be limited to reviewer designate, seed-enroll, activate, suspend, revoke, supersede and credential-rotation approval for this exact profile. No onward delegation is permitted. Root retains constitutional amendment/appointment/revocation; ordinary Accepting Authority and qualification coordinator acquire no new implicit powers. Grant identity, lifetime, exact dimensions and key binding MUST be independently verified before use.

Basis: Constitution C/D/H/I/J; P07/P08/P10; explicit proposed extension

### R11 Authority separation

The same scoped RPA MAY sign designation and enrollment/activation; separate authorities are not required. The RPA/provisioner MUST differ from the recipient by actor/key/controller, and provisioning MUST be independent of reviewed creator/formation signer/qualifier/publisher/promoter roles. An independence evidence assessor MUST differ from recipient and provisioner/controller and reviewed prohibited roles. Root constitutional acceptor MUST NOT use acceptance as its own enrollment. Root and ordinary Accepting Authority keys MUST remain distinct.

Basis: P03/P24/P25; proposed least-power provisioning and assessor constraints

### R12 Scope and order

Enrollment MUST be campaign-specific, not a global ACTIVE status. All action/resource/candidate/domain/repository/lane/profile/campaign values MUST match exact finite sets; wildcard, case folding, empty or unspecified dimensions MUST fail. Proposed order domain everarcade.reviewer.q1/v1 MUST be admitted by an explicit constitutional-Git-ancestry bridge. Events use integer sequence,event pairs; signing order MUST be greater than the named predecessor and no earlier than primitive/grant effectiveness. Cross-domain comparison without an accepted bridge MUST fail. Timestamps MAY corroborate but MUST NOT establish order.

Basis: P08/P12/P13; proposed domain bridge

### R13 Bootstrap

The seed MUST pin canonical origin, accepted constitutional acceptance hash, admitted Root ID/public-key hash, accepted policy and primitive/schema hashes, order baseline, permitted acquisition channels, approving authority, provisioner and recipient role. It MUST also pin historical evidence admission manifest, lane instructions and all currently deciding inputs. Later qualification contracts/methods and source acquisition refs MUST be explicitly NOT_YET_APPLICABLE until such action is separately authorized; they MUST never be silently omitted when deciding. Canonical descriptors or admitted content-addressed/credential/derivable inputs MUST resolve with verified bytes. A developer-local path or mutable URL alone MUST fail.

Basis: P03/P19/P20/P21

### R14 Reviewer-controlled provisioning

Reviewer MUST generate or supply its own credential and sign a domain-separated challenge containing actor, key, scope and governance predecessor. Private key bytes MUST stay under reviewer control and MUST NOT be requested, generated for the reviewer by the operator, escrowed by the operator or included in evidence. Evidence MUST include reviewer control attestation plus proof of possession and independently verified control provenance. A signature alone cannot prove exclusive custody. If custody cannot be established, return EVIDENCE_INCOMPLETE; known operator custody MUST reject.

Basis: P16; proposed custody contract

### R15 Canonical bytes and signatures

All primitive objects MUST use UTF-8 JSON restricted to ASCII strings, integer numbers and no duplicate keys, floating-point values or Unicode normalization ambiguity. Canonical serialization MUST sort object keys, use comma/colon without spaces and no trailing newline. Object IDs MUST be SHA256(canonical object bytes), excluding any detached signature. Signature payload MUST be ASCII everarcade:reviewer-primitive:v1 followed by NUL and canonical object bytes. Signature profile MUST be minisign-ed25519/v1 using canonical minisign public-key text and existing P16 key hash derivation. Exact envelope MUST bind object digest, key ID and detached minisign signature. Verification MUST check bytes, schema, signature, issuer grant and scope separately.

Basis: P16/P17; proposed canonical profile

### R16 Canonical publication and atomicity

Proposed canonical lane registry MUST be governance/reviewers/q1 with content-addressed records under objects/sha256 and an index referencing exact immutable identities. Its governance ref MUST be refs/heads/governance/reviewer-enrollment-q1. Constitutional activation MUST approve this target before any use. Updates MUST consume exact predecessor commit/index and use compare-and-swap; unrelated writes MUST reject. A fully verified complete successor tree is the atomic unit; partial writes cannot activate. Same event already applied is idempotent with no order advance; stale/conflicting predecessor rejects. Publication and independent read-back are mandatory.

Basis: P06/P07/P21; proposed target and transaction

### R17 Rotation

Rotation MUST use a new reviewer-controlled key, new control proof, old-key continuity signature, scoped RPA authorization and a current signed successor enrollment/activation. Old key becomes SUPERSEDED at the new effective order; completed earlier evidence stays attributable. Without old-key proof, suspend the old enrollment and require explicit Root-authorized recovery/identity revalidation and new designation; MUST NOT assert unproven continuity. Rotation MUST NOT rewrite earlier evidence or backdate a key.

Basis: P14/P15/P16; proposed recovery limitation

### R18 Suspension revocation supersession

Scoped RPA or Root acting within its existing revocation power MUST sign target, grounds, current effective order and impact. SUSPENDED denies new reviewer use; reinstatement MUST be a new activation after complete revalidation. REVOKED is terminal for that enrollment. SUPERSEDED preserves the old object and names a new designation/enrollment. Later events MUST NOT rewrite historical participation or invalidate earlier signatures by fiat. A governed present reliance hold MAY suspend reliance on named past evidence without rewriting attribution. Conflicting events at equal order MUST fail closed.

Basis: P14/P15/P23; proposed typed reviewer lifecycle

### R19 No historical manufacture

All enrollment and independence evidence created now MUST identify present evaluation and immutable historical sources where relevant. It MUST NOT claim reviewer participated historically or repair missing historical scope/lifecycle/order/schema/separation. Current ACTIVE_REVIEWER permits present evaluation of immutable history only within the accepted reliance policy; no automatic dependency-chain closure occurs.

Basis: P19/P25/P27

### R20 Fresh onboarding and validation

A new reviewer MUST supply identity/control evidence and public credential; obtain independent eligibility assessment; receive authorized designation; receive and acknowledge exact admitted seed through independent governed channel; obtain signed enrollment then activation; independently acquire canonical records in a clean context. Verifiers MUST validate all schemas, hashes/signatures, required issuer grants, role evidence, order, state, scope and bootstrap. Resource limits or unavailable evidence MUST deny activation, not imply trust.

Basis: P03/P05/P17/P19/P24; proposed workflow

### R21 Versioning and acceptance

Primitive ID EVL-REVIEWER-DESIGNATION-AND-SEED-ENROLLMENT-0001 version 0.1.0-candidate MUST bind all schemas, verifier and vectors. Semantic changes require a new reviewed version and constitutional acceptance. Proposed constitutional version 3.0.0-candidate and registry v3 MUST add this exact annex/order bridge/role model while preserving the existing policy and authorities; no real actor grant is part of this acceptance. Root authorization under the preexisting constitution, external signature, canonical successor and read-back MUST precede reliance.

Basis: Constitution I/J; P07; proposed minimal extension

## Rationale (nonnormative)

The accepted policy requires independently provisioned reviewer trust but does not define an executable enrollment mechanism. This candidate provides that mechanism without choosing a reviewer. It proposes narrowly scoped powers through an explicit constitutional extension. Signed evidence remains accountable evidence, not proof of unobservable facts; incomplete custody or role coverage cannot pass. The extra Q1 self-review/isolation restrictions are prospective proposals, not historical requirements.

## Exact proposed scope

```json
{
  "action": "current-evidence-review",
  "campaign": "Q1-27-object-rederivation",
  "candidate": "world.evr-candidate:sha256:38b4ac8b157f4e015cd0dd5acf9780de13b80fed1ffe61e6aeece062d9d83cdb",
  "domain": "world.evr",
  "lane": "q1-authority-independent",
  "profile": "everarcade.reviewer.q1/v1",
  "repository": "everarcade-standards"
}
```

## Normative evidence-admission interface

EVIDENCE-AND-ADMISSION-CONTRACT.json is part of this candidate edition. The factual evidence assessor MUST be a registered independent witness with verified key and complete R11 independence, admitted by the scoped RPA. This grants the witness no governance or qualification powers. The RPA MUST verify witness provenance and complete bounded role coverage; a signature alone MUST NOT prove truth. A production admission adapter MUST independently establish constitutional acceptance, RPA grant, key/scope/lifecycle and canonical currentness before applying the primitive. The included reference verifier is intentionally fixture-only until a separately accepted execution route exists.
