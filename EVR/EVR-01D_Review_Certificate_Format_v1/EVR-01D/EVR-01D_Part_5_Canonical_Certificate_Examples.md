# EVR-01D --- Review Certificate Format v1

# Part 5 --- Canonical Certificate Examples

Status: Candidate Draft

------------------------------------------------------------------------

# Purpose

This document provides normative example Review Certificates.

These examples are intended for:

-   validator development
-   interoperability testing
-   documentation
-   conformance suites

Values are illustrative.

------------------------------------------------------------------------

# Example 1 --- PASS

``` json
{
  "certificate_id":"EVRCERT-2026-000001",
  "review_id":"EVR-04R",
  "verdict":"PASS",
  "issued_at":"2026-07-25T19:15:00Z",
  "package_digest":"c8f96f...",
  "artifact_root":"31bc8d...",
  "lineage":{"status":"issued"},
  "signatures":[
    {
      "algorithm":"ed25519",
      "key_id":"reviewer-01",
      "signature":"BASE64..."
    }
  ]
}
```

Expected validation result:

    VALID

------------------------------------------------------------------------

# Example 2 --- PASS_WITH_DEBT

``` json
{
  "certificate_id":"EVRCERT-2026-000002",
  "review_id":"EVL-03RC1",
  "verdict":"PASS_WITH_DEBT",
  "technical_debt":[
    "Missing replay fixture",
    "Future canonical profile"
  ]
}
```

Validation:

    VALID

Debt SHALL NOT invalidate the certificate.

------------------------------------------------------------------------

# Example 3 --- PASS_WITH_CONDITIONS

``` json
{
  "certificate_id":"EVRCERT-2026-000003",
  "verdict":"PASS_WITH_CONDITIONS",
  "conditions":[
    {
      "severity":"blocking",
      "description":"Receipt binding required before release."
    }
  ]
}
```

Consumers SHOULD expose conditions to users.

------------------------------------------------------------------------

# Example 4 --- FAIL

``` json
{
  "certificate_id":"EVRCERT-2026-000004",
  "verdict":"FAIL",
  "findings":[
    "Artifact root mismatch",
    "Signature verification failed"
  ]
}
```

Expected validation:

    VALID CERTIFICATE
    FAILED REVIEW

A failing review is still a valid certificate.

------------------------------------------------------------------------

# Example 5 --- BLOCKED

``` json
{
  "certificate_id":"EVRCERT-2026-000005",
  "verdict":"BLOCKED",
  "reason":"Required artifacts unavailable."
}
```

------------------------------------------------------------------------

# Example 6 --- SUPERSEDED

``` json
{
  "certificate_id":"EVRCERT-2026-000006",
  "lineage":{
     "status":"superseded",
     "successor_certificate_id":"EVRCERT-2026-000009"
  }
}
```

Consumers SHOULD prefer the successor.

------------------------------------------------------------------------

# Example 7 --- REVOKED

``` json
{
  "certificate_id":"EVRCERT-2026-000007",
  "lineage":{
     "status":"revoked"
  },
  "revocation":{
      "reason":"Compromised signing key"
  }
}
```

Revocation does not erase historical existence.

------------------------------------------------------------------------

# Example 8 --- XRPL Anchor

``` json
{
  "anchors":[
    {
      "network":"xrpl",
      "transaction_id":"ABC123...",
      "ledger_index":95010213
    }
  ]
}
```

------------------------------------------------------------------------

# Example 9 --- Xahau Anchor

``` json
{
  "anchors":[
    {
      "network":"xahau",
      "transaction_id":"XAH123...",
      "ledger_index":1234901
    }
  ]
}
```

------------------------------------------------------------------------

# Example 10 --- Multi-Signature

``` json
{
  "signatures":[
    {
      "key_id":"reviewer"
    },
    {
      "key_id":"organization"
    },
    {
      "key_id":"release-authority"
    }
  ]
}
```

Multiple signatures increase trust but SHALL NOT change review
semantics.
