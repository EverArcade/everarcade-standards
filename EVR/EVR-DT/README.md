# EVR-DT — Digital Twin Candidate Standards

Status: **Candidate draft; not adopted, implemented, certified, or tested.** No R3 change or execution authorization.

## Candidate standards

- **EVR-DT-01 — Identity and lifecycle.** Stable twin/source IDs, owner references, authority scope, revision, audited state transitions. Digital ownership never proves physical ownership.
- **EVR-DT-02 — Spatial and entity mapping.** Coordinate frames, units, transform version, uncertainty, observation time, provenance; visual fidelity does not imply live linkage.
- **EVR-DT-03 — Synchronization and provenance.** Source identity, observed/ingested timestamps, freshness bounds, digests, conflicts; distinguish replica, one-way shadow, and authorized bidirectional twin.
- **EVR-DT-04 — Commerce and fulfillment.** Merchant remains authoritative for payments, inventory, refunds and fulfillment; world holds verified references, not payment secrets; replay must never repeat real-world effects.
- **EVR-DT-05 — Agent permissions and actuation.** Agent identity separate from customer/operator/merchant; capabilities scoped, expiring and revocable; physical actions require explicit authorization; model output is not authority.
- **EVR-DT-06 — Evidence and replay.** Content-addressed observations, canonicalization profile, source digests, artifact references, verifier identity, evidence limitations; deterministic replay excludes external side effects.
- **EVR-DT-07 — Portability and federation.** Versioned manifests, licensed assets, authority bindings, dependency digests, conflict rules, migration and revocation; no unsupported compatibility claims.

## Conformance design

Each standard requires a normative schema, positive and negative fixtures, digest verification, artifact-reference resolution, authority checks, and an independently reviewable result. Negative cases include stale-as-live inventory, forged paid events, replay-triggered charges, cross-tenant actuation, missing artifacts and incompatible version imports. **All tests NOT_RUN.** The adapter to the actual EVR-01A verification record and EVR-01B package manifest is **OPEN**; no schema compatibility is claimed. EVR-01C/D review/certificate artifacts are never fabricated.

## External alignment

Informative alignment targets: ISO 23247 (manufacturing digital twin framework) and W3C Web of Things (device interoperability). This draft does not claim compliance with either.

## Launch firewall

No changes to the frozen R3 successor, no production credentials, network actions, deployment, payment execution or physical actuation are authorized here. Candidate status does not imply independent review or adoption.
