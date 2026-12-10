# World links and travel

**Lifecycle** Candidate Standard  
**Module key** `portal`  
**Revision** `0.1.0-candidate.1`  
**Profile** `network`  
**Dependencies** [discovery](discovery.md), [session](session.md), [passport](passport.md)

## Proposed contract

Bind source, destination, requested entry context and accepted profiles. Destination decides admission. User sees destination before consent. A link can carry a scoped referral without granting entitlement or importing state.

## Data exchanged

- source and destination
- profile hints
- return context
- destination admission result

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Open from a second client implementation, deny stale destinations and altered scopes, and prove travel alone never consumes assets.

## Contribution entry point

DHD and world authors: build a two-world handoff with consent and denial.
