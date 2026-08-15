# Governed world execution binding v1

Identity: `world.evr.governed-execution-binding.v1`.

The canonical binding is strict JSON with UTF-8 strings, decimal integers, booleans, arrays in declared semantic order, and object keys serialized lexicographically. Unknown and duplicate fields reject. Its publication identity is the SHA-256 digest of the canonical object with `publication_identity` omitted, domain-separated by `world.evr.governed-execution-binding.v1`.

Only `ACTIVE` permits new execution contexts. `SUPERSEDED`, `REVOKED`, and `DEPRECATED` remain historically verifiable but cannot authorize new contexts. Status changes and successors are append-only authenticated governance publications.
