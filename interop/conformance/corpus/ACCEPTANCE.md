# From fixture baseline to candidate acceptance

The executable baseline covers 40 interoperability candidates and records 116
passing synthetic checks. The fixture implementation and inputs define the
scope of this result. See [coverage and results](evidence.json) and the
[module evidence requests and source pins](sources.json).

| Evidence still needed | What to attach to an acceptance change |
| --- | --- |
| Exact bindings | Versioned encodings, identifiers, units, limits, refusal behavior, dependency revisions and compatibility impact. Pin the supported world.evr v1 interface wherever a runtime claim applies. |
| Real implementation runs | Named positive and refusal runs on an exact implementation, artifact, fixture suite, configuration and environment. Include commands and result artifacts for reproduction. |
| Independent interoperability | Pinned producer and consumer implementations and their exchanged artifacts, with results for both directions wherever the contract is bidirectional. |
| Authority and witness verification | Reviewed signing transcripts and policy versions, with purpose and audience binding, key validity, rotation, revocation and historical verification evidence. Treat PQ or hybrid support as a separately verified profile. |
| Provider, gateway and ledger bindings | Provider restore and replay evidence, operator-confirmed Passport encoding and recovery cases, and network-scoped settlement or bridge evidence with documented finality and reconciliation. State the environment for each result. |
| Maintainer acceptance | Per-candidate scope, evidence links, residual findings and a recorded maintainer decision. Use NOT_RUN for checks without execution evidence. |

For each module, use its `candidate_evidence_requested` in
[sources.json](sources.json) and its executed slices in [evidence.json](evidence.json)
to choose the next implementation and refusal cases. Record under which
synthetic policy a fixture passed before claiming broader behavior. Acceptance
and any runtime release decision follow the [standards lifecycle](../../../GOVERNANCE.md).
