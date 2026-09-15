# EVL-AUTHORITY-ADMISSION-AND-RELIANCE-POLICY-0001

Version: **0.1.0-candidate**

# CANDIDATE — NOT ACCEPTED

This document proposes governance rules. It has no operative authority. MUST, MUST NOT and MAY apply only within the proposed policy; they do not authorize actions in this task.

## Normative definitions

### Authority

The governed permission of an identified actor, through an admitted chain, to perform a specified action within scope and time; possession of a key MUST NOT suffice.

### Trust Root

An existing authority boundary whose establishment and admission are accepted under the constitution and whose remaining parent obligation is discharged by an explicit constitutional bootstrap or an already admitted predecessor. A verifier MUST NOT infer a root from a self-signature.

### Authority Record

An immutable, versioned record stating an authority identity, issuer, subject, scope, lifecycle and authentication bindings. It MUST have a resolvable schema and digest.

### Actor

A stable registered identity and its recorded control principal; an alias or role label MUST NOT create permission or independence.

### Signing Key

An exact public verification key and algorithm profile. Private signing material MUST NOT be an input to a reviewer verifier.

### Key Registration

An authenticated binding of exact public key/fingerprint to actor, role and activation/lifecycle. It MUST NOT confer authority without a grant.

### Grant

An accepted, effective authority record specifying permitted actions, targets, constraints and an issuer authorized to grant them.

### Delegation

A grant transferring a permitted subset of an issuer’s authority with explicit depth/redelegation limits. A child MUST NOT widen the parent.

### Scope

The intersection of action, object/resource, candidate/release, namespace/governance, repository/publication and temporal constraints.

### Governed Action

An identified proposed or historical action, target, actor/key and authoritative order, including formation, release attestation, publication, promotion or qualification when governed.

### Admission

A deterministic structural and authority validation decision; ADMITTED MUST NOT itself mean ACCEPTED or authorize execution.

### Acceptance

An explicit decision by the already authorized constitutional or delegated accepting authority, bound to exact bytes and the applicable lifecycle process.

### Effective Time

The accepted order point when a record begins to authorize actions. Filesystem timestamps MUST NOT determine it.

### Revocation

An authorized signed termination of future permission at a specified effective point; it MUST be distinguished from a present-day reliance hold on disputed historical evidence.

### Supersession

An accepted successor relationship terminating predecessor permission for new action at the successor effective point while retaining immutable historical records.

### Historical Validity

Whether an action satisfied the accepted rules, authority and key lifecycle at its own action point; current status MUST NOT be projected backward.

### Reviewer

An identified reviewing actor satisfying the applicable independent-control and access requirements.

### Reliance

Use of a verified claim as deciding authority for a governed action or current assessment. RELIANCE_GRANTED MUST require all deciding predicates to pass.

### Reviewer-Accessible

Obtainable by the intended reviewer through one of the permitted, immutable-bound access classes, with required entitlements and reconstruction inputs.

### Canonical Publication Lineage

The named governance origin and accepted publication history bound to immutable commits/objects and authenticated lifecycle records; a branch name alone MUST NOT constitute an immutable identity.

### Governed Credential

An access entitlement issued under an identified authorized access policy to the intended reviewer role. Its issuance MUST confer no signing or governance power; secret values MUST NOT enter evidence.

## Normative rules

### P01 — Scope and non-scope

This policy MUST govern verifier reliance on trust roots, registrations, grants/delegations, keys, governed signatures and authority chains for standards/governance actions in everarcade-standards and world.evr. It MUST NOT grant any action authority, extend jurisdiction to treasury, host administration or repository ownership, decide disclosure, or constitute publication, qualification, release or promotion.

### P02 — Candidate boundary

This edition MUST remain CANDIDATE — NOT ACCEPTED until the separate constitutional governance procedure accepts an exact edition and its activation record. All candidate-policy simulations MUST be labelled DESIGN VALIDATION ONLY and MUST NOT change any existing verdict or authority state.

### P03 — Trust seed provisioning

A reviewer MUST start with a recorded seed enrollment containing canonical origin, constitutional acceptance identity/hash, exact admitted root authority ID and public-key hash, accepted policy/profile hashes, order baseline and permitted acquisition channels. Enrollment MUST come from an already admitted predecessor-root chain or the exact one-time founding procedure expressly authorized by the existing constitution, and MUST be delivered through an independently governed reviewer provisioning channel. The enrollment MUST record the approving authority, provisioner, recipient role and authenticated artifact identities. A candidate, signer, repository branch, self-signature, or this unaccepted policy MUST NOT supply its own admission. Missing enrollment evidence MUST yield UNPROVABLE.

### P04 — Trust-root admission

TRUST_ROOT_ADMITTED MUST require verified immutable establishment/acceptance identities, admitted constitutional jurisdiction and authority class/scope, verified required signatures, valid effective order, reviewer-accessible public material and a discharged parent requirement. The only parent-free exception MUST be the constitution’s existing one-time founding bootstrap. A claimed new root without that basis MUST be TRUST_ROOT_REJECTED. An unproven deciding check MUST yield TRUST_ROOT_REJECTED with cause UNPROVABLE, not a declaration that no legitimate root exists. Root neutral aliases MUST resolve to the same established authority.

### P05 — Record stages

The verifier MUST distinguish WELL_FORMED (schema/identity syntax), ADMITTED (all required structural and authority predicates), ACCEPTED (authenticated competent lifecycle decision) and RELIED_UPON (successful action-specific reliance). No earlier stage MUST imply a later stage. Admission MUST check schema, immutable bytes, required formation/signatures, accepted issuer, full scope, chronology, lifecycle/conflicts and accessible provenance.

### P06 — Acceptance and lifecycle

Records MUST carry a typed lifecycle: standards DRAFT/CANDIDATE/ACCEPTED/DEPRECATED/SUPERSEDED/REVOKED; actors REGISTERED/SUPERSEDED/REVOKED; keys and grants ACTIVE/SUPERSEDED/REVOKED, with EXPIRED when a bound ends; formation authority MAY additionally be CONSUMED. These states MUST NOT be interchangeable. Exact signed acceptance/activation MUST identify object hashes, authority, predecessor, effective order, conditions and required publication. Git presence or an embedded status string MUST NOT establish acceptance. Candidate-labelled historical bytes MAY be interpreted through an already valid exact-byte activation record.

### P07 — Competent acceptance and effectiveness

Constitutional or load-bearing authority-policy changes MUST follow constitutional amendment authorization by EVERARCADE-STANDARDS-GOVERNANCE-ROOT-01, with a canonical proposal/payload, verified root signature, version change, explicit effective commit/order, registry update and migration. Ordinary Accepting Authority ACCEPT/REJECT MUST remain limited to its existing delegated ordinary scope. Conditional acceptance MUST list machine-evaluable conditions; any false or unknown condition MUST prevent effectiveness. The effective point MUST be no earlier than all required acceptance, formation and canonical publication prerequisites. A later acceptance MUST NOT backdate an earlier action.

### P08 — Scope dimensions

Every grant and action MUST resolve action, object/resource, candidate/release, standards/governance namespace, repository/publication target and temporal scope. Each non-temporal dimension MUST be a nonempty finite exact set or an explicit NOT_APPLICABLE marker permitted by the accepted action profile. Unspecified values MUST yield UNPROVABLE. Case folding, prefix matching, fuzzy identity matching and ALL/ANY/* wildcards MUST NOT be used. General constitutional jurisdiction MUST be expanded only by an accepted action-profile mapping, never by an implicit universal administrator role.

### P09 — Scope definitions and historical digests

A named scope MUST resolve an immutable accepted definition containing its version, permitted/denied actions, dimensions, temporal rules and delegation limits. A schema constant or scope label alone MUST NOT suffice. Denied actions MUST be subtracted before intersection. Future formation-transaction signing MUST require its exact action/object class and candidate or successor-subject binding; store admission MUST separately bind the store transition, repository, predecessor and candidate/subject. Release, publication, qualification and promotion MUST require their own explicit action grants. New definitions MUST receive new versioned identities and MUST NOT be assigned to historical unresolved scope digests. Missing historical scope definitions MUST remain UNPROVABLE.

### P10 — Delegation permission and depth

An issuer MUST hold accepted effective authority to grant the child action within its explicit delegation jurisdiction. Delegable scope MUST be distinguished from personal execution permission; constitutional appointment power MUST NOT make the root a universal action executor. Every child MUST specify parent grant identity, remaining delegation depth, allowed redelegation actions and constraints. A child depth MUST be a nonnegative integer strictly less than the parent’s remaining depth; zero MUST prohibit further delegation. Missing permission/depth MUST yield UNPROVABLE, and explicit no-delegation MUST reject a child. The historical accepting-authority and issuer no-onward-delegation restrictions MUST be preserved.

### P11 — Deterministic intersection

For each explicit authority-parent path, the verifier MUST intersect allowed-minus-denied action sets and all resource/candidate/namespace/repository sets; temporal intervals MUST intersect by maximum start and minimum end. A child MUST be a subset of every parent constraint. An empty intersection MUST return AUTHORITY_NOT_VALID_FOR_ACTION. A requested dimension outside the result MUST reject. Missing dimensions or unresolved definitions MUST yield UNPROVABLE. The verifier MUST NOT union alternate grants to manufacture missing permission.

### P12 — Typed chronology

New records under this policy MUST use a registered order-domain ID and accepted integer sequence/event pair (sequence,event_index), compared lexicographically only within that domain. Members of one accepted atomic package MAY share a sequence but MUST have an explicit event order where precedence matters. Equal order plus identical immutable event is idempotent; equal order plus conflicting lifecycle identity MUST reject. Signed timestamps MAY corroborate order but MUST NOT replace it. Cross-domain comparison MUST require an accepted immutable order bridge. Historical commit-effective rules MUST use exact commit ancestry and the then-accepted binding, not filesystem mtime or current branch position.

### P13 — Intervals and historical validity

New policy intervals MUST be half-open [not_before,not_after); explicit null not_after MAY mean unbounded only where the accepted parent scope permits it. At action order the root, grant/delegation, key registration and scope MUST all be effective, unexpired and unrevoked, with required separation. Historical records MUST retain their then-accepted interval/order interpretation; unknown historical boundary semantics MUST yield UNPROVABLE, not be replaced by this new half-open convention. Current authority MUST NOT be projected backward.

### P14 — Revocation authority and descendants

A revocation MUST be signed by an admitted root or an issuer holding explicit revoke authority for the exact record/class and jurisdiction. It MUST bind reason, affected identities, authoritative effective order and descendant impact. Permission MUST cease at that order; all descendant reliance requiring the revoked link MUST fail for actions at or after it. Expiry or supersession of a parent MUST have the same path effect. A child MUST NOT survive by omitting the parent check.

### P15 — Historical signature effect and disputes

The default under this policy MUST be prospective revocation: later revocation MUST NOT invalidate an earlier valid historical signature or silently rewrite its verdict. New revocation under this policy MUST NOT claim retrospective grant removal. A key-compromise or evidentiary dispute MAY cause an authorized present-day reliance hold that names the affected evidence, reason and review process; the hold MUST deny current reliance while leaving historical attribution and original verdict bytes unchanged. Pre-existing exceptional historical semantics MUST be applied only with their already accepted exact governing record. Unknown or contradictory lifecycle/hold evidence MUST deny reliance.

### P16 — Key-to-actor binding

A verifier MUST obtain exact public-key bytes, the accepted encoding/algorithm, SHA256(lowercase algorithm profile || NUL || canonical public-key bytes), the full lowercase fingerprint and sha256:<fingerprint> key ID. It MUST verify control proof, admitted registration, stable actor/role, accepting registration authority, effective order and replacement/revocation history. A valid signature from an unbound key MUST NOT establish authority. Replacing a key MUST create an explicit signed successor; actor or key registration alone MUST grant zero authority.

### P17 — Signature authority

AUTHORIZED_SIGNATURE MUST equal cryptographic_signature_valid AND key_actor_binding_valid AND authority_scope_valid_at_action_time AND chronology_valid AND separation_requirements_valid AND schema_canonicalization_valid, with accepted issuer/root path and no unresolved lifecycle conflict. Signature algorithm, envelope version, exact signed-byte selection, encoding, domain, serialization and newline rules MUST be resolved by the accepted versioned profile. A matching cryptographic result MUST NOT substitute for any other term.

### P18 — Governed-action admission

An action admission request MUST bind action ID/type, target object identities, candidate/release or governed non-applicability, actor, registered key, authority-parent chain, action order, policy/standards edition and reviewer context. The verifier MUST return ADMITTED, REJECTED or UNPROVABLE with deterministic reason codes and deciding evidence. ADMITTED MUST NOT execute the action. Any deciding unknown MUST fail closed for reliance.

### P19 — Reviewer bootstrap inputs

A reviewer MUST use the enrolled canonical entrypoint and immutable seed commitments, accepted root discovery rule, public keys, schemas/canonicalization, permitted generic tools and any explicitly governed credential. All acquisition MUST bind actual bytes to those identities. A mutable alias MAY locate a pinned object but MUST NOT replace the pin. Historical verification MAY use a correctly pinned admitted cache; new execution MUST also meet its accepted currentness synchronization requirement. Developer-local unstated fallback MUST NOT establish trust.

### P20 — Permitted access classes

CANONICAL_LINEAGE MUST bind accepted origin, commit/object path and verified checksum/signature. PUBLIC_CONTENT_ADDRESSED_EXTERNAL MUST additionally have an admitted canonical descriptor identifying the exact external digest, format, durability and permitted source; the URL alone MUST NOT suffice. GOVERNED_CREDENTIAL_ACCESS MUST bind that immutable descriptor plus an authorized access policy, reviewer entitlement and successful byte retrieval, without recording secrets. INDEPENDENTLY_DERIVABLE MUST bind an accepted deterministic recipe, exact accessible inputs, tool profile and recomputed digest. Any other class MUST be NOT_REVIEWER_ACCESSIBLE.

### P21 — Required publication and accessible inventory

Trust-root establishment/enrollment descriptors, authority registrations, grants/delegations, key registrations/public keys, revocations/supersessions/holds, acceptance records, schemas/canonicalization and signature envelopes/preimages MUST all be reviewer-accessible when deciding reliance. Root/acceptance/currentness discovery descriptors MUST be on the canonical reviewer lineage. Their payloads MAY use admitted content-addressed external, governed-credential or derivable references under P20. Publication-dependent acceptance MUST remain ineffective until its complete package is available. A valid but unavailable package MUST not authorize reliance.

### P22 — Recursion and edge typing

The verifier MUST follow typed authority-parent obligations, validate each issuer/grant link, and terminate only at an accepted TRUST_ROOT_ADMITTED node with its parent obligation discharged. It MUST reject authority-parent cycles, dangling parents and alternate unadmitted roots. Hash, signature/preimage, locator and provenance backlinks MUST NOT be mistaken for authority-parent edges. Resource depth limits MUST return UNPROVABLE/RESOURCE_LIMIT and MUST NOT imply trust.

### P23 — Conflict and precedence

Within an admitted registry view there MUST be exactly one active Governance Root and exactly one active ordinary Accepting Authority per namespace, as existing governance requires. Exact aliases of the same immutable identity MAY deduplicate. Conflicting active key/actor bindings, competing grants for one identity/order, contradictory revocations or unbound supersession MUST reject reliance. An accepted signed successor with exact predecessor and later comparable order MAY supersede a record prospectively. Overlapping independent grants MUST be evaluated as explicit paths, not unioned; no convenience-based or newest-filename precedence is permitted.

### P24 — Separation matrix

For new actions under this policy, Governance Root and ordinary Accepting Authority signing keys MUST differ. A qualifier MUST differ from candidate creator and formation signer by registered actor and, where both sign, key. An independent reviewer MUST differ from creator, formation signer, qualifier, publisher and promoter by actor, signing key where present, and registered controlling principal; aliases/service lanes MUST NOT satisfy independence. Organization separation MUST be required only when the accepted action profile explicitly requires it. Creator and signer MAY coincide if their grants permit; publisher and promoter MAY coincide if separately granted. All specified non-separation permissions MUST NOT waive independent review. Missing identity/control-principal evidence MUST yield UNPROVABLE. Evaluation MUST use identities at the action, not current labels. An accepted action profile MUST identify the participating and reviewed roles at that stage; future unperformed roles MUST NOT be required prematurely. FORMATION_SIGN and STORE_ADMIT MUST include creator, formation signer and reviewer; QUALIFY MUST additionally include qualifier; RELEASE_ATTEST MUST include release signer and prior formation/qualification roles; PUBLISH and PROMOTE MUST include their respective actor and prior reviewed roles. Root/ordinary-acceptor key separation MUST remain a registry constraint. Unspecified action profiles MUST be UNPROVABLE.

### P25 — Exceptions and historical separation

Mandatory root/acceptor key separation and independent reviewer separation MUST NOT be waived under this policy. Any other exception MUST be a prospective exact-action, bounded-order exception signed by the already empowered root, with conflict disclosure and independent review; the exception MUST NOT apply to its own issuer’s independence check or broaden any grant. Historical actions MUST be tested against their already accepted separation rules, retaining any constitutionally explicit historical exception. This policy MUST NOT assert that new independence rules existed before its effective point.

### P26 — Reliance and fail-closed states

RELIANCE_GRANTED MUST require exact applicable object identities, ADMITTED action/chain, accepted applicable standards/policy, valid action-time scope/signature/order/separation, complete reviewer-accessible dependencies and no unresolved conflict or active reliance hold. INVALID, UNPROVABLE, UNAVAILABLE and NOT_REVIEWER_ACCESSIBLE MUST all produce RELIANCE_DENIED. A valid but unpublished dependency MUST produce an access gap, not fabricated invalidity. Best-effort production authority MUST NOT be permitted.

### P27 — Historical application and existing ratification

After separate acceptance, this policy MAY specify how a current verifier evaluates immutable historical evidence. It MUST NOT manufacture historical grants, redefine a historical scope digest, register keys backward, alter candidate/rev9/formation bytes, or rewrite old verdicts. The existing root-ratified EVL-LABS-AUTHORITY-01 historical ordinary world.evr registration MAY be recognized only under its exact already accepted scope, key and effective-commit evidence; it MUST NOT be extended to formation grants. Missing historical evidence MUST remain UNPROVABLE.

### P28 — Versioning and transition

The policy ID MUST be EVL-AUTHORITY-ADMISSION-AND-RELIANCE-POLICY-0001; this proposed edition MUST be 0.1.0-candidate. A changed semantic permission, failure condition, scope, historical rule, bootstrap, access or independence rule MUST create a new immutable version and acceptance decision. Editorial corrections MUST also preserve old bytes and receive an identified successor. Adoption MUST bind the exact reviewed edition hashes and required constitutional/registry successor and migration; a version label alone MUST NOT accept it. Old assessments MUST retain the policy edition used.

### P29 — Acceptance package and non-execution

The local governance package MUST include machine/human policy, conformance vectors/results, rationale/impact, nonbinding 201 simulation, retroactivity review, accepting-authority proof, predecessor identities and proposed lifecycle procedure. The separate acceptance task MUST refresh authoritative currentness, resolve concurrent predecessors, obtain required independent review and root authorization, and form the accepted version/registry/migration records. This drafting task MUST NOT sign, accept, publish, issue an effective order, qualify or promote.

## Normative machine binding

The companion JSON encodes the same clauses, definitions, required predicates, seven scope dimensions, stage-specific separation matrix, chronology, access and fail-closed rules. An accepted edition MUST bind both exact human and machine hashes. Any contradiction MUST deny reliance pending competent resolution; neither artifact may silently override the other. The reference interpreter is design-only and does not establish fact provenance or operational authority.

## Rationale — non-normative

- **P01**: Admission policy determines when evidence may be relied upon; it is not a grant.
- **P02**: The authoring task is separate from adoption.
- **P03**: Makes initial trust explicit without creating another founder or granting a developer a bootstrap bypass.
- **P04**: Separates procedural rejection from proof of invalidity.
- **P05**: Avoids upgrading a valid signature or parse into permission.
- **P06**: Uses existing class-specific lifecycle semantics.
- **P07**: This policy cannot be ordinary-adopted around the constitutional authority.
- **P08**: Provides deterministic matching while preserving existing jurisdiction.
- **P09**: Closes the resolver rule without fabricating the two executor scope commitments.
- **P10**: A broad role name cannot authorize onward grants.
- **P11**: Child scope never broadens its parent.
- **P12**: Eliminates ambiguous equality and cross-clock comparisons.
- **P13**: Defines future bounds without retroactive reinterpretation.
- **P14**: Every chain link remains relevant at action time.
- **P15**: Separates cryptographic/historical truth from permission to rely today.
- **P16**: Binds attribution independently of scope.
- **P17**: Retains the existing exact-byte signature successes without declaring authority.
- **P18**: Same predicate applies to each governed action class.
- **P19**: Existing bootstrap manifests supply material, not independent authority.
- **P20**: Defines permitted external and credential references explicitly as a proposal.
- **P21**: Distinguishes validity from availability without a hidden local dependency.
- **P22**: Avoids both infinite authority recursion and false cycle findings.
- **P23**: History may contain multiple versions without multiple simultaneous authorities.
- **P24**: Adds explicit prospective review independence; does not rewrite historical obligations.
- **P25**: Prevents a self-authorization or retroactive independence shortcut.
- **P26**: No partial success authorizes production reliance.
- **P27**: Existing exceptional records are preserved, not generalized.
- **P28**: Version changes never mutate accepted history.
- **P29**: Review-ready proposal is separate from authority execution.

## Existing authority route — non-normative

The existing Governance Root, EVERARCADE-STANDARDS-GOVERNANCE-ROOT-01, is competent for the proposed constitutional/registry lifecycle route. The separate acceptance task must verify current authority and perform the required version/effective-point/migration process. Neither authoring this file nor verifying its conformance vectors accepts it.
