# Health, telemetry and audit export

**Lifecycle** Candidate Standard  
**Module key** `observability`  
**Revision** `0.1.0-candidate.1`  
**Profile** `extension`  
**Dependencies** [hosting](hosting.md), [evidence](evidence.md), [privacy](privacy.md)

## Proposed contract

Define versioned health and metric identifiers, clock semantics, correlation and redaction. Keep operational telemetry separate from committed runtime evidence. Scope provider and operator attestations to what they observed.

## Data exchanged

- provider or operator ID
- metric identifier and unit
- timestamp and period
- redaction policy

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Feed two providers into an independent collector. Detect stale telemetry and preserve verifiability when operational metrics are absent.

## Contribution entry point

Operations authors: ship synthetic status and redaction examples.
