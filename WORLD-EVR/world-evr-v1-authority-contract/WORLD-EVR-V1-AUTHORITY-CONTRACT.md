# world.evr v1 Authority Contract — Technical Candidate v1

Status: technically resolved; normative authority pending.

## A. Canonical Compiler Authority

Candidate: the `everarcade-compiler` repository's Rust `world`/`world-evr` CLI and canonical encoder/verifier, for profile `world.evr/1.0-graph-runtime-v1`. It produces the normative archive. The platform JavaScript SDK is subordinate and must delegate or prove byte identity.

## B. Canonical world.evr/1.0 Package

The existing normative `world.evr/1.0` package is the sole distributable authority. The compiler envelope is internal. The graph profile adds hash-bound canonical members under `runtime/graph-runtime-v1/`. Package, manifest, world, state, receipt, continuity, and primitive identities retain their distinct definitions.

## C. Canonical Graph Runtime Adapter

`everarcade.world-graph-adapter.v1` accepts only a verified canonical package, copies and validates compiler-emitted graph/genesis bytes, deterministically projects the strict runtime manifest, and emits `WorldGraphBinding v1`. Binding ID is placed in manifest `trust_identity`. It binds the exact qualified candidate commit/tree, R3 qualification, internal Graph system identity, and scheduler reliance.

## D. Verification Order

Package → roots/world identity → dependencies/profile → binding → strict intake → exact runtime qualification → authority readiness → governed execution.

## E. Version and Migration

Any load-bearing package, identity, canonicalization, mapping, profile, or intake change requires an explicit new version and migration proof. No silent reinterpretation.

## F. Trust and Reliance

Graph Runtime R3 Linux/filesystem/authority/storage/effect assumptions remain. The compiler, package verifier, binding verifier, immutable dependency resolver, and distribution transport add explicit trust boundaries. No hidden workspace state is permitted.

This candidate has no normative effect until an Accepting Authority adopts it in `everarcade-standards`.
