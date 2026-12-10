# Learning and partner integrations

**Lifecycle** Candidate Standard  
**Module key** `education`  
**Revision** `0.1.0-candidate.1`  
**Profile** `extension`  
**Dependencies** [passport](passport.md), [governance](governance.md), [privacy](privacy.md)

## Proposed contract

Bind learning activity and issuer-scoped achievement claims with audience and consent. Export minimal progress records with defined retention and revocation. Grant classroom access through scoped admission.

## Data exchanged

- activity and issuer
- audience
- consent and completion references
- issuance and revocation state

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Admit a classroom group with limited permissions. Reject wrong-audience achievement and exercise consent withdrawal.

## Contribution entry point

Education partners: propose one portable activity and completion receipt.
