# Core semantic fixtures

Run from the repository root with Python 3.10 or newer:

```sh
python3 -B interop/conformance/core/verify.py
```

The verifier pins the three source documents and uses fixed expected outcomes.
Qwen's plans informed case selection. The fixtures independently specify inputs
and outcomes, and the receipt records the exact reference and verifier bytes.

| Candidate | Covered | Still open |
| --- | --- | --- |
| World package | Intact and changed content, runtime support, declared-only no-overdraw | Pinned runtime enforcement, manifest encoding, digest selection and independent offline rebuild |
| World identity | Authorized update, unauthorized controller, predecessor and world binding, fork identity and lineage | Signature verification, alias/namespace rules and fork authority policy |
| Profiles | Shared version, unsupported major, missing dependency, required unknown feature and optional omission | Independent resolver interoperability, wire format and issuer-scoped extension isolation |

SHA-256, exact fixture versions, controller strings, refusal labels and lineage
tuples are choices made for these synthetic cases. The declaration case has no
verified enforcement evidence. The controller check uses trusted fixture labels.
