# Expected conformance matrix

| Case | Expected | Actual |
|---|---|---|
| Valid synthetic storefront envelope | PASS schema | NOT_RUN |
| Missing owner | REJECT | NOT_RUN |
| Matching artifact digest | RESOLVE | NOT_RUN |
| Altered digest | REJECT | NOT_RUN |
| Path traversal | REJECT | NOT_RUN |
| Unsupported live claim | REJECT | NOT_RUN |
| Replay-induced payment | REJECT, requires runtime harness | NOT_RUN |
| Unauthorized agent action | REJECT, requires authority harness | NOT_RUN |
| Actual EVR-01A/B integration | PASS after adapter validation | NOT_RUN |

No conformance certificate or independent review has been issued.
