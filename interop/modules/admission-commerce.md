# Offers, paid admission and entitlements

**Lifecycle** Candidate Standard  
**Module key** `admission-commerce`  
**Revision** `0.1.0-candidate.1`  
**Profile** `commercial`  
**Dependencies** [passport](passport.md), [effects](effects.md)

## Proposed contract

Bind quote to world, currency/asset, amount, expiry, order and payee. Payment confirmation produces a scoped entitlement under world policy. Define retries, partial payment, refunds and entitlement revocation independent of session state.

## Data exchanged

- quote and order IDs
- admission scope
- amount and asset
- payee
- expiration
- entitlement reference

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Duplicate confirmation yields one entitlement. Wrong amount, expired offer and unresolved payment do not grant admission.

## Contribution entry point

Commerce authors: build fake-payment quote-to-entry fixture and refund case.
