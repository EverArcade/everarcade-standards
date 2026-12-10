# Standards lifecycle

| Status | Meaning |
| --- | --- |
| Roadmap proposal | A proposed contract boundary with a contribution starting point. |
| Candidate Standard | A versioned contract open to review and implementation. Candidate requirements and encodings may change. |
| Accepted Standard | A revision with a recorded maintainer approval, resolved review findings, and evidence supporting the claimed scope. |

## Candidate review

Submit changes by pull request. Identify the producer, consumer, dependency revisions, and compatibility impact. For a wire binding, specify encoding, units, identifiers, limits, and refusal behavior. Where a runtime claim applies, pin the exact candidate and use its supported interfaces.

## Acceptance evidence

- Publish reproducible accepted and refused vectors and, for interoperability claims, results from independent producer and consumer implementations.
- Record PASS only with a named test or reviewer artifact bound to the exact revision, evaluated subject, and environment. Record unexecuted checks as NOT_RUN.
- Record scope, residual findings, reviewer or maintainer decision, and evidence links in the accepting change. Implementation and runtime release approvals retain their own evidence and scope.

The legacy EVR packages retain the lifecycle recorded in the [standards index](STANDARDS-INDEX.md). The interoperability registry tracks candidate keys and revisions. Assign wire identifiers and namespace guarantees in reviewed bindings.
