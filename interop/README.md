# EverArcade interoperability candidate standards

Independent builders can use world.evr as a generalized execution substrate and define their own worlds, rules, engines and providers. Worlds that want to join the EverArcade network can share these contracts at the points where clients, worlds and services exchange data or evidence. Compatibility is a claim about a named profile and version, within a declared scope.

## Contract boundaries

| Layer | Owns |
| --- | --- |
| world.evr v1 | Runtime package semantics, deterministic execution, journal, receipts and replay behavior for the pinned implementation. |
| Interoperability modules | Shared declarations, trust policies, exchanged data, dependency negotiation and conformance evidence. |
| World application | Gameplay, economics, rendering, social policy, supported imports and admission decisions. |
| Adapters and operators | External observations and effects, custody, hosting, data availability and operations. The application receives typed evidence through declared interfaces. |
| EVR review baseline | Independent review ceremony, packages, records and certificates. See the [standards index](../STANDARDS-INDEX.md). |

The v1 runtime profile needs an immutable release binding and candidate mapping before acceptance. The earlier public preview remains a reference for comparison. See the [standards lifecycle](../GOVERNANCE.md) for evidence and acceptance requirements. The [candidate adoption record](CANDIDATE-ADOPTION.md) defines contributor status, and this corpus uses [Apache-2.0](../LICENSE).

## Profiles

| Profile | Selection and intended evidence |
| --- | --- |
| Core | All seven core modules for a portable, independently replayable world. Demonstrate package, run, verify and discovery-independent evidence with two independent consumers. |
| Network | Core plus discovery and session for discoverable worlds. Add passport when gated, travel for cross-world links, portable state for exchanged entities, and transfer only for an agreed source/destination disposition. Travel includes the passport dependency even if policy admits guests. |
| Adapter | Core plus each selected module's dependencies. Name providers, environments, external networks, evidence sources and limits. |
| Commercial | Core plus selected admission commerce or settlement dependencies. Demonstrate order and entitlement separately from ledger finality. |
| Extension | Declare each supported extension with its dependency closure. Local features can use separate namespaces. |

An optional gateway-to-world integration profile, [gateway-to-world](gateway-profile.md), lets a world accept entry slips from an outside gateway through one admission interface. A world.evr world does not need it. It maps the Passport operator's slip format as its first binding ([Passport v1 mapping](gateway-profile-passport-v1-mapping.md)) and has [conformance levels and a checklist](gateway-profile-conformance.md) and a [simulated fixture](gateway-profile-fixture/README.md). It is a Roadmap proposal and every conformance result is NOT_RUN.

The registry below uses candidate module keys. The [machine-readable registry](module-registry.json) records revisions, lifecycle and dependencies. An advertisement declares the supported module and profile revisions, required features and optional features. Consumers must agree on compatible revisions and limits before an irreversible action. Unknown major versions and required extensions produce an explicit refusal. Define error classes for invalid input, unsupported feature, unauthorized scope, expired evidence, conflict, not yet final and unavailable dependencies in each reviewed binding. Errors must preserve idempotency and avoid leaking private data.

## Module registry

| Candidate standard | Profile | Dependencies |
| --- | --- | --- |
| [World package and Factory](modules/world-package.md) | core | Pinned runtime |
| [World identity and revisions](modules/world-identity.md) | core | `world-package` |
| [Capabilities and compatibility profiles](modules/profiles.md) | core | `world-identity` |
| [Commands, events and receipts](modules/commands.md) | core | `world-package`, `world-identity` |
| [Replay, checkpoints and witness evidence](modules/evidence.md) | core | `commands` |
| [Authority, delegation and signature agility](modules/authority.md) | core | `world-identity` |
| [Conformance and certification claims](modules/conformance.md) | core | `profiles`, `evidence`, `authority` |
| [Discovery, registry and endpoints](modules/discovery.md) | network | `profiles`, `authority` |
| [Client join, session and state sync](modules/session.md) | network | `discovery`, `commands` |
| [Identity, membership and admission](modules/passport.md) | network | `session`, `authority` |
| [World links and travel](modules/portal.md) | network | `discovery`, `session`, `passport` |
| [Portable entities, inventory and provenance](modules/portable-state.md) | network | `world-identity`, `authority` |
| [Inter-world asset and state transfer](modules/transfer.md) | network | `portable-state`, `portal`, `evidence` |
| [External observations and effect reconciliation](modules/effects.md) | adapter | `commands`, `authority` |
| [Provider placement and operations](modules/hosting.md) | adapter | `profiles`, `discovery`, `authority` |
| [Archives, operator succession and migration](modules/continuity.md) | adapter | `hosting`, `evidence` |
| [Offers, paid admission and entitlements](modules/admission-commerce.md) | commercial | `passport`, `effects` |
| [Settlement and treasury boundaries](modules/settlement.md) | commercial | `effects`, `authority` |
| [Xahau transitions and XRPL export adapter](modules/xahau.md) | adapter | `effects`, `evidence`, `settlement` |
| [Community flows and approvals](modules/governance.md) | extension | `commands`, `authority`, `effects` |
| [Privacy, disclosure and data portability](modules/privacy.md) | extension | `authority`, `profiles` |
| [Client assets and presentation bindings](modules/presentation.md) | extension | `session`, `portable-state` |
| [Reproducible simulations and experiments](modules/experiments.md) | extension | `evidence`, `portable-state` |
| [Health, telemetry and audit export](modules/observability.md) | extension | `hosting`, `evidence`, `privacy` |
| [Learning and partner integrations](modules/education.md) | extension | `passport`, `governance`, `privacy` |
| [Agent and automation participation](modules/agents.md) | extension | `governance`, `effects`, `privacy` |

## World-type modules

The [game, simulation and artificial-life profiles](world-type-profiles.md) define the domain contracts that build on the interoperability layer.

| Candidate standard | Dependencies |
| --- | --- |
| [Scenario and ruleset manifest](modules/scenario.md) | `world-package`, `profiles` |
| [Model entities, state and units](modules/model-state.md) | `scenario` |
| [Time, scheduling and randomness](modules/schedule.md) | `scenario`, `commands` |
| [Actions, transitions and interventions](modules/actuation.md) | `model-state`, `schedule` |
| [Players, roles and game sessions](modules/game-session.md) | `session`, `actuation` |
| [Objectives, results and scoring](modules/game-results.md) | `game-session`, `evidence` |
| [Run plans, ensembles and resume](modules/model-run.md) | `schedule`, `model-state`, `experiments` |
| [Measurements and dataset export](modules/model-observation.md) | `model-run`, `evidence` |
| [Benchmarks, calibration and validation](modules/model-validation.md) | `model-observation` |
| [Digital organisms, environments and lifecycle](modules/alife-organisms.md) | `actuation` |
| [Digital traits and inheritance](modules/alife-inheritance.md) | `alife-organisms`, `schedule` |
| [Population, lineage and ecology](modules/alife-populations.md) | `alife-organisms`, `model-observation` |

## Digital twins and treasury

| Candidate standard | Pilot |
| --- | --- |
| [Digital twin synchronization](modules/twin-synchronization.md) | [Sensor replay](pilots.md#sensor-replay) |
| [Treasury policy and accounting](modules/treasury-policy-accounting.md) | [Paid world session](pilots.md#paid-world-session) |

## Standards roadmap

The [standards roadmap](standards-roadmap.md) lists additional builder, world, research and platform contract boundaries with proposed priorities and evidence.

## Contributor workflow

1. Pick a module and identify the producer, consumer and world-facing boundary. Mark evidence as proposed, implemented or verified in a named environment.
2. Propose a versioned schema, units and canonical encoding. Specify identity and hash domains, verification order, trust assumptions, retry behavior, failure cases and compatibility across revisions. Bind upstream dependencies by immutable version.
3. Supply examples and accepted/refused vectors. Include exact bytes or reproducible fixture generation, expected outcomes, a test runner and immutable evidence references. Runtime enforcement claims require an executed test of the pinned runtime.
4. Validate independent producer and consumer implementations, including offline replay where applicable. Record PASS only with a named test or reviewer artifact bound to the evaluated subject and exact scope. Record missing evidence as NOT_RUN.
5. Seek review and an explicit lifecycle decision before publishing an accepted specification. Record the accepted IDs and namespaces in the index at that point.

## First integration demonstration

Package two small worlds through the Factory and verify their histories independently. Publish signed descriptors for both and join one from a browser client. Open a world link to the other, redeem a scoped admission slip once and show that an expired or reused slip is refused. Add a portable item and demonstrate import policy separately from exclusive transfer. Restore a checkpoint on a second host and verify the continuity evidence. Run Xahau and XRPL adapter tests with separate evidence for transition, settlement and hosting. Use synthetic fixtures before requesting any network test.

## Project references

- [Public compiler reference](https://github.com/lj26ft/everarcade-compiler)
