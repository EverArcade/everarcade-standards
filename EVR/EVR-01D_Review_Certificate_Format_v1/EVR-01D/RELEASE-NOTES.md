# EVR-01D 1.0.0-rc.1 Release Notes

This release candidate is suitable for independent implementation and review.
It supports EVR review certificates for successful, conditional, failed, and
blocked reviews; exact EVR-01B/EVR-01C evidence binding; deterministic replay;
optional structural XRPL or Xahau anchors; and immutable supersession or
revocation state.

The implemented signature profile is `ED25519-RAW-v1`. Minisign is intentionally
not advertised by this release candidate. Ledger anchors are structurally
validated but not queried over a network.

This release candidate is not an Accepted Standard and does not accept any
certificate subject.
