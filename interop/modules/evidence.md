# Replay, checkpoints and witness evidence

**Lifecycle** Candidate Standard  
**Module key** `evidence`  
**Revision** `0.1.0-candidate.1`  
**Profile** `core`  
**Dependencies** [commands](commands.md)

## Proposed contract

Bind claim type, package and runtime pins, initial state, ordered inputs, checkpoint range, resulting commitments and verifier identity. Declare witness trust policy, history coverage and freshness independently of replay. Give partial evidence an explicit status.

## Data exchanged

- claim and subject
- verifier and runtime pins
- range and roots
- witness context
- coverage and result

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Independent replay matches commitments. Altered input, missing history prefix and stale or wrong-subject witness fail their respective claims.

## Contribution entry point

Verifier authors: publish positive and refusal vectors against pinned candidate output. Map ceremony evidence to EVR-01 and its companion standards.
