# Standards roadmap

This inventory adds 36 candidate areas to the 40 candidate standards in the [interoperability corpus](README.md). A roadmap entry is a proposed contract boundary. Review whether it belongs in an existing module, as a profile binding, or as its own specification before assigning an identifier.

| Priority | When to specify |
| --- | --- |
| Early | Needed for outside developers to build, distribute, load and update modules consistently. |
| Pilot | Needed when one of the first world or platform pilots offers the feature. |
| Adoption | Specify when a concrete pair of implementations needs to exchange the listed data. |

## Build, distribute, and upgrade

| Priority | Proposed standard | Shared boundary | Related drafts | First evidence |
| --- | --- | --- | --- | --- |
| Early | Module manifest and resolver | IDs, versions, feature flags, dependency locks and conflict resolution | [profiles](modules/profiles.md) | Two builders resolve the same locked dependencies offline. |
| Early | Module configuration and secrets references | Typed settings, defaults, overrides and references to injected credentials | [world-package](modules/world-package.md) | Run the same artifact in two environments with explicit config pins and redacted output. |
| Early | Executable module lifecycle and permissions | Initialization, invocation, resource budgets, declared capabilities and shutdown behavior | [world-package](modules/world-package.md), [authority](modules/authority.md) | A module runs with only its declared grants and produces consistent budget-exceeded outcomes. |
| Early | Module artifact distribution and provenance | Artifact descriptors, mirrors, signatures, source linkage and integrity | [world-package](modules/world-package.md), [authority](modules/authority.md) | Fetch the same module from two mirrors and reject a mismatched digest. |
| Early | Schema and state migration | Compatibility classes, migration ordering, dependency upgrades, cutover and recovery | [profiles](modules/profiles.md), [continuity](modules/continuity.md) | Upgrade a saved world and verify the before/after state and restart behavior. |
| Adoption | Developer tools exchange | Stable diagnostic IDs, source spans, project inspection and editor integration | [world-package](modules/world-package.md) | Two authoring tools render the same build diagnostics. |
| Adoption | Templates, samples and fixture packs | Template metadata, inputs, generated package identity and expected evidence | [conformance](modules/conformance.md) | Two SDKs generate and verify comparable minimal worlds. |
| Adoption | License and attribution metadata | Rights declarations, dependencies, reuse conditions and notices | [world-package](modules/world-package.md), [presentation](modules/presentation.md) | Package export preserves component-level attribution. |
| Adoption | Module catalog and maintenance metadata | Publisher identity, supported versions, deprecation, successor links and discoverability | [discovery](modules/discovery.md), [profiles](modules/profiles.md) | A builder resolves a maintained replacement and sees compatibility limits. |

## Games, worlds, and creators

| Priority | Proposed standard | Shared boundary | Related drafts | First evidence |
| --- | --- | --- | --- | --- |
| Pilot | Spatial exchange and scene streaming | Coordinates, transforms, chunk boundaries, levels of detail and update order | [model-state](modules/model-state.md), [presentation](modules/presentation.md) | Two clients load the same tiled scene and align shared objects. |
| Pilot | Input and accessibility declarations | Action names, remapping, assistive alternatives and accessibility capability metadata | [session](modules/session.md), [presentation](modules/presentation.md) | Keyboard and controller clients produce the same authoritative action. |
| Pilot | Inventory and item operations | Stacking, containers, equip, consume, provenance and ownership changes | [portable-state](modules/portable-state.md), [actuation](modules/actuation.md) | An exported inventory preserves item identity and counts across two tools. |
| Pilot | Progression and achievements | Issuer-scoped progression claims, unlocks, version changes and verification | [game-results](modules/game-results.md), [authority](modules/authority.md) | Another world recognizes one opted-in achievement with evidence. |
| Pilot | World editing and collaborative publishing | Draft revisions, edit permissions, conflict resolution and publication provenance | [world-identity](modules/world-identity.md), [governance](modules/governance.md) | Two editors reconcile a concurrent change and publish a signed revision. |
| Adoption | Matchmaking, parties and tournaments | Compatibility, queue status, invitation scope and match lineage | [game-session](modules/game-session.md), [game-results](modules/game-results.md) | Two match services can hand off a party to a compatible session. |
| Adoption | Quests, dialogue and branching content | Portable objectives, prerequisites, branches and completion evidence | [scenario](modules/scenario.md), [actuation](modules/actuation.md) | Two tools render the same quest state and evaluate completion identically. |
| Adoption | Social presence and communications | Audience, presence expiry, consent, block behavior and channel permissions | [session](modules/session.md), [privacy](modules/privacy.md) | A cross-world presence update respects both worlds' visibility rules. |
| Pilot | Moderation and appeals | Scoped decisions, duration, evidence access, appeal and revocation | [governance](modules/governance.md), [privacy](modules/privacy.md) | A world reverses a moderation decision and propagates the scoped update. |
| Adoption | Localization and content classifications | Locale fallback, translation keys, advisories and age-appropriate discovery labels | [discovery](modules/discovery.md), [presentation](modules/presentation.md) | Two clients resolve the same locale fallback and advisories. |

## Science and simulations

| Priority | Proposed standard | Shared boundary | Related drafts | First evidence |
| --- | --- | --- | --- | --- |
| Pilot | Scientific model exchange | Variables, equations or executable references, assumptions and boundary conditions | [model-state](modules/model-state.md), [scenario](modules/scenario.md) | Two tools import the same small model and reconstruct its parameter definitions. |
| Pilot | Numerical methods and tolerances | Solver identity, precision, error budgets and supported reproducibility classes | [schedule](modules/schedule.md), [model-validation](modules/model-validation.md) | A benchmark reports exact replay or bounded numerical agreement under declared criteria. |
| Pilot | Experiment and dataset provenance | Source datasets, transformations, calibration versions and run lineage | [model-run](modules/model-run.md), [model-observation](modules/model-observation.md) | Trace a reported measurement back to immutable inputs and transforms. |
| Adoption | Co-simulation and model coupling | Exchange variables, time synchronization, units and coupling failure semantics | [model-state](modules/model-state.md), [schedule](modules/schedule.md), [effects](modules/effects.md) | Two component models reproduce a shared coupling trace after a restart. |
| Adoption | Geospatial and sensor inputs | Coordinate reference systems, observation time, uncertainty and recorded external data | [model-observation](modules/model-observation.md), [effects](modules/effects.md) | Replay a recorded dataset with consistent coordinates and sampling boundaries. |
| Adoption | Scientific reports and replication records | Hypothesis or question, run references, analysis artifacts and claim scope | [model-validation](modules/model-validation.md), [conformance](modules/conformance.md) | A second team reproduces a reported figure from pinned data and analysis. |
| Adoption | Agent behavior and policy provenance | Policy or model version, observation/action contract and recorded decisions | [agents](modules/agents.md), [actuation](modules/actuation.md), [schedule](modules/schedule.md) | Replay a toy agent population from recorded decisions and named environmental inputs. |

## Operations, trust, and commerce

| Priority | Proposed standard | Shared boundary | Related drafts | First evidence |
| --- | --- | --- | --- | --- |
| Pilot | Backup, availability and retention declarations | Replication, retention periods, retrieval integrity and recovery objectives | [continuity](modules/continuity.md), [privacy](modules/privacy.md) | Retrieve a checkpoint after losing the primary archive and verify its manifest. |
| Pilot | Provider capacity, resource accounting and limits | Meter definitions, quotas, placement constraints and evidence | [hosting](modules/hosting.md), [observability](modules/observability.md) | Two providers produce comparable usage records under the same declared units. |
| Pilot | Provider and operator service agreements | Authority scope, incident notice, service commitments and operator handoff evidence | [hosting](modules/hosting.md), [continuity](modules/continuity.md) | An operator handoff preserves declared commitments and incident history. |
| Pilot | Federation governance and trust registries | Policy versions, trusted namespaces, membership, disputes and revocation | [authority](modules/authority.md), [discovery](modules/discovery.md), [governance](modules/governance.md) | Two registries apply an issuer removal and converge under the same policy revision. |
| Pilot | Security lifecycle and update advisories | Affected artifact ranges, verified replacements, revocation and disclosure metadata | [world-identity](modules/world-identity.md), [authority](modules/authority.md) | Two catalog clients identify the same affected artifacts and verify a replacement. |
| Pilot | Billing, refunds and financial reconciliation | Usage invoices, credits, refund claims, ledger references and dispute state | [admission-commerce](modules/admission-commerce.md), [settlement](modules/settlement.md) | Reconcile a duplicate invoice event and a partial refund against recorded settlement. |
| Adoption | Asset marketplace and licensing transactions | Offers, entitlements, transfer conditions, provenance and sales evidence | [transfer](modules/transfer.md), [settlement](modules/settlement.md) | Complete a synthetic sale with independently verified disposition and entitlement. |
| Adoption | Custody and vault control profiles | Vault inventory claims, approval boundaries, recovery policy and independent reconciliation | [settlement](modules/settlement.md), [authority](modules/authority.md) | Reconcile a simulated vault with threshold approval, role revocation and a refused withdrawal. |
| Adoption | Federated identity recovery and delegation | Account recovery, issuer changes, delegated rights and cross-world revocation | [passport](modules/passport.md), [authority](modules/authority.md), [privacy](modules/privacy.md) | Recover an account and verify the old grant is denied across participating worlds. |
| Adoption | Transparency and audit export | Append-only statement history, evidence inclusion and verifier access scope | [evidence](modules/evidence.md), [governance](modules/governance.md), [observability](modules/observability.md) | Independent readers agree on published statement history and detect a missing entry. |

## Candidate standards with pilot build cards

- [Digital twin synchronization](modules/twin-synchronization.md) and its [sensor replay pilot](pilots.md#sensor-replay).
- [Treasury policy and accounting](modules/treasury-policy-accounting.md) and its [paid world session pilot](pilots.md#paid-world-session).

## Contributor starting point

Start with the Early module manifest and resolver, configuration, lifecycle and permissions, distribution, and migration contracts. Exercise them against a minimal third-party module with a locked dependency, scoped permissions, a reproducible package, and a saved-state upgrade. Use the [world-type pilot profiles](world-type-profiles.md) to give that module a real producer and consumer. Each draft follows the existing evidence rule. PASS requires a named test or reviewer artifact bound to the evaluated subject.

Worlds declare capabilities they actually support. Shared standards are valuable where independently built tools need to agree on a boundary. Feature policy, content and implementation choices remain with the people building each world.
