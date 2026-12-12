# Identity, membership and admission

**Lifecycle** Candidate Standard  
**Module key** `passport`  
**Revision** `0.1.0-candidate.1`  
**Profile** `network`  
**Dependencies** [session](session.md), [authority](authority.md)

## Proposed contract

Bind issuer, target world/action, challenge ID, short expiration, single-use grant and proof type. Consume atomically before admission. Wallet/NFT IDs stay outside the slip. Ledger holding and shielded proof use the same admission interface with distinct trust and privacy profiles. Recovery policy can supersede an old holding.

## Data exchanged

- issuer
- world and action
- challenge ID
- expiry
- proof type
- single-use grant ID
- signature

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

One winner under parallel redemption. Deny expired, replayed, wrong-scope and superseded credentials while new wallet passes. Verify schema and logs have no wallet/NFT IDs in world-side records.

## Contribution entry point

Commons and Passport authors: align RPs and denial vocabulary with the existing pilot, and name revocation owner and privacy observers.

## Profiles that build on this module

The optional draft [gateway-to-world integration profile](../gateway-profile.md) proposes a binding for these semantic fields, outcome codes, atomic redemption at the grant consumer and recovery semantics. Its first binding is the Passport operator's slip format ([mapping](../gateway-profile-passport-v1-mapping.md)). It does not change this module's contract. This module governs where the two differ. Passport is optional, and world.evr works without it.
