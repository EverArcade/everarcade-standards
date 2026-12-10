# World-type profiles

These candidate profiles describe what a builder needs when they want other tools or worlds to understand their domain-specific data. Each profile includes the [core dependency closure](README.md#profiles). Add network, hosting or commerce features when the world uses them.

| Profile | Required domain modules | Conditional modules | First demonstration |
| --- | --- | --- | --- |
| Shared game session | [Scenario](modules/scenario.md), [model state](modules/model-state.md), [schedule](modules/schedule.md), [actions](modules/actuation.md), [game session](modules/game-session.md) | [Game results](modules/game-results.md) when exporting results or scores. [Presentation](modules/presentation.md) when sharing presentation assets. State portability and transfer depend on the feature. | A two-client session with reconnect and one independently verified outcome. |
| Reproducible simulation | [Scenario](modules/scenario.md), [model state](modules/model-state.md), [schedule](modules/schedule.md), [interventions](modules/actuation.md), [run plan](modules/model-run.md), [measurements](modules/model-observation.md) | [Validation](modules/model-validation.md) for benchmark agreement or real-world validity claims. | A parameter sweep with one resumed replicate and analysis from an exported dataset. |
| Artificial life | Reproducible simulation profile plus [digital organisms](modules/alife-organisms.md) and [populations](modules/alife-populations.md) | [Digital inheritance](modules/alife-inheritance.md) for a world that claims inherited traits or evolutionary lineage. | A seeded toy Vivarium with lifecycle events and population measurements, including an extinct replicate. |

A single world may advertise multiple profiles. The proposed modules share scenario, state, timing and action definitions so game and research tools can understand the same world. Each profile can version independently. Implementers declare limits, dependencies and exact evidence for the profile they claim.
