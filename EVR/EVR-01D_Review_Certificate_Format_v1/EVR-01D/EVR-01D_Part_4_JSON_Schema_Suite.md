# EVR-01D --- Review Certificate Format v1

# Part 4 --- Machine-Readable Schema Suite

Status: Candidate Draft

------------------------------------------------------------------------

# Overview

This document defines the normative JSON Schema objects required by
EVR-01D.

Schema set:

-   common-definitions.v1.schema.json
-   evr-review-certificate.v1.schema.json
-   evr-signature-record.v1.schema.json
-   evr-artifact-manifest.v1.schema.json
-   evr-anchor-record.v1.schema.json
-   evr-lineage-record.v1.schema.json

------------------------------------------------------------------------

# schema/common-definitions.v1.schema.json

``` json
{
 "$schema":"https://json-schema.org/draft/2020-12/schema",
 "$id":"https://everarcade.org/schema/common-definitions.v1.schema.json",
 "title":"Common Definitions",
 "definitions":{
   "sha256":{
      "type":"string",
      "pattern":"^[A-Fa-f0-9]{64}$"
   },
   "rfc3339":{
      "type":"string",
      "format":"date-time"
   },
   "identifier":{
      "type":"string",
      "minLength":1
   }
 }
}
```

------------------------------------------------------------------------

# schema/evr-signature-record.v1.schema.json

``` json
{
 "type":"object",
 "required":[
   "algorithm",
   "key_id",
   "signature"
 ],
 "properties":{
   "algorithm":{"type":"string"},
   "key_id":{"type":"string"},
   "signature":{"type":"string"},
   "created_at":{"type":"string","format":"date-time"}
 }
}
```

------------------------------------------------------------------------

# schema/evr-anchor-record.v1.schema.json

``` json
{
 "type":"object",
 "required":[
   "network",
   "transaction_id",
   "anchored_at"
 ],
 "properties":{
   "network":{"enum":["xrpl","xahau","other"]},
   "transaction_id":{"type":"string"},
   "ledger_index":{"type":"integer"},
   "anchored_at":{"type":"string","format":"date-time"}
 }
}
```

------------------------------------------------------------------------

# schema/evr-lineage-record.v1.schema.json

``` json
{
 "type":"object",
 "properties":{
   "predecessor_certificate_id":{"type":"string"},
   "successor_certificate_id":{"type":"string"},
   "status":{
      "enum":[
        "issued",
        "superseded",
        "revoked",
        "archived"
      ]
   }
 }
}
```

------------------------------------------------------------------------

# schema/evr-artifact-manifest.v1.schema.json

``` json
{
 "type":"object",
 "required":[
   "entries"
 ],
 "properties":{
   "entries":{
      "type":"array",
      "items":{
        "type":"object",
        "required":[
           "path",
           "sha256",
           "size"
        ],
        "properties":{
           "path":{"type":"string"},
           "sha256":{"type":"string"},
           "size":{"type":"integer"},
           "media_type":{"type":"string"}
        }
      }
   }
 }
}
```

------------------------------------------------------------------------

# schema/evr-review-certificate.v1.schema.json

``` json
{
 "$schema":"https://json-schema.org/draft/2020-12/schema",
 "title":"EVR Review Certificate",
 "type":"object",
 "required":[
   "certificate_id",
   "review_id",
   "issued_at",
   "verdict",
   "package_digest",
   "artifact_root",
   "signatures"
 ],
 "properties":{
   "certificate_id":{"type":"string"},
   "review_id":{"type":"string"},
   "issued_at":{"type":"string","format":"date-time"},
   "verdict":{
      "enum":[
         "PASS",
         "PASS_WITH_DEBT",
         "PASS_WITH_CONDITIONS",
         "FAIL",
         "BLOCKED"
      ]
   },
   "package_digest":{"type":"string"},
   "artifact_root":{"type":"string"},
   "lineage":{"$ref":"evr-lineage-record.v1.schema.json"},
   "anchors":{
      "type":"array",
      "items":{"$ref":"evr-anchor-record.v1.schema.json"}
   },
   "signatures":{
      "type":"array",
      "minItems":1,
      "items":{"$ref":"evr-signature-record.v1.schema.json"}
   }
 }
}
```

------------------------------------------------------------------------

# Schema Validation Requirements

Implementations MUST reject:

-   duplicate object keys
-   missing required members
-   unsupported schema versions
-   malformed SHA-256 values
-   malformed timestamps
-   invalid verdict enumerations

Schema validation SHALL occur before cryptographic verification.
