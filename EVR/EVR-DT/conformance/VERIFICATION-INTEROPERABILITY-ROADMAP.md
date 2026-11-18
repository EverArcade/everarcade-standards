# Full verification and interoperability layer — proposed standards families

**VFY-01 Evidence envelope and claim ladder**: design/synthetic/observed/replayed/independently reviewed statuses; versioned schemas and truthful labels.
**VFY-02 Content addressing and canonicalization**: digest algorithms, canonical JSON, package graph, signature domain separation and dependency closure.
**VFY-03 Authority and delegated capabilities**: operator/agent/customer/merchant identity, revocation, tenancy, signer roles, expiry and key custody.
**VFY-04 Replay and external-event boundary**: deterministic reducer inputs, observation receipts, clock policies, no repeated external side effects.
**VFY-05 Independent verifier protocol**: reproducible verifier version, challenge/response, evidence request, disclosure, conflict-of-interest and reviewer outcomes.
**VFY-06 Conformance profiles**: executable positive/negative fixtures, compatibility levels, test matrices, attestations and unsupported claims.
**INT-01 World artifact and World Factory export**: versioned bundles, build provenance, dependency graph and migration.
**INT-02 Runtime/host portability**: state snapshots, continuity, restart, upgrade, rollback, Evernode/HotPocket adapter boundary.
**INT-03 Identity and wallet interoperability**: Xaman sign-in, session proofs, nonce, cross-device authorization and replay protection.
**INT-04 Commerce and real-world side effects**: merchant system of record, signed observations, refunds, idempotency and privacy.
**INT-05 Agent interoperability**: capability handoff, provenance, sandboxing, human approval, deterministic/non-deterministic boundaries.
**INT-06 Cross-world discovery and federation**: names, schemas, asset licensing, portability, authority conflicts and revocation.
**INT-07 Spatial, accessibility and social portability**: assets, coordinate systems, avatars, interaction and accessibility.
**INT-08 Research/ALife interoperability**: hypothesis and protocol provenance, negative results, experiment fixtures, biological ontology and replay claims.

## Dependency order
First align VFY-01..06 with existing EVR-01..01D, avoiding duplicate or contradictory standards. Next implement INT-01/02 for the World Factory → governed runtime → Evernode vertical slice; INT-03/04 for Xaman and Stripe pilot; INT-05/06/07/08 after core verification works.

## R3 firewall
R3 is P0. No new standard changes the frozen R3 candidate, runner, verifier, authority, packet, or Dane's re-test scope. Reuse independently accepted R3 evidence after the re-test, not before. All integration claims remain UNTESTED until exercised.
