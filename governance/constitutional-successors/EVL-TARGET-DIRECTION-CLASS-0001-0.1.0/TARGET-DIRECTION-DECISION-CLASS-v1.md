# Target Direction Decision class v1

CANDIDATE — NOT ACCEPTED

This class MUST mean only: Candidate X is the selected intended successor path, subject to separately governed prerequisites. It MUST NOT mean production currentness. The frozen38b decision MUST remain unchanged and ineffective throughout class construction/acceptance.

## scope

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

{
  "domain": "world.evr",
  "repository": "everarcade-standards",
  "actions": [
    "submit_direction",
    "accept_direction",
    "supersede_direction",
    "revoke_direction"
  ]
}

## authority

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

{
  "submit": "EVL-LABS-AUTHORITY-01 signs sponsorship of immutable owner instruction, after binding submitter to an admitted actor/key; user message alone is not authenticated submitter identity",
  "accept": "EVERARCADE-STANDARDS-GOVERNANCE-ROOT-01 through explicit new intent-only administration annex; this grants no ordinary standards or production acceptance",
  "supersede_revoke": "Same Root intent-only authority; prospective signed successor and canonical readback",
  "separation": "Ordinary sponsor and Root accepter use existing distinct registered keys; neither may substitute. No new role/actor appointed. No onward delegation."
}

## lifecycle

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

{
  "PROPOSED": "No effect; immutable submitted direction",
  "ACCEPTED": "Valid signed decision, no effectiveness before publication/readback",
  "EFFECTIVE": "Complete canonical decision successor and independently verified publication/readback",
  "SUPERSEDED": "Exact predecessor replaced by authorized prospective direction successor; original record unchanged",
  "REVOKED": "Signed prospective revocation of direction only; no production rollback"
}

## effectiveness

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

[
  "class canonically accepted under preexisting Root amendment authority",
  "schema and immutable owner/candidate/DAG bindings valid",
  "admitted submitter and sponsored ordinary signature valid",
  "Root direction signature valid with registered active scope/key",
  "predecessor/order fresh and no competing active direction for domain/review line",
  "canonical exact signed successor published and independently read back",
  "non-promotion contract and exact allowed write set pass"
]

## DAG

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

"Freeze exact digest; all prerequisites remain unsatisfied until separately proven. DAG update requires new signed direction successor and applicable authority proof for changed requirements; direction powers cannot waive governing prerequisites."

## conflicts

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

"Identical already-effective instance is idempotent, no new order. Different instance at same target/prestate rejects. One active direction per domain/review line; supersede must identify exact active predecessor. Revocation prevents future direction reliance, leaves historical signatures and production untouched. Unsigned withdrawal applies only to unpublished proposal; effective revocation requires Root."

## order

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

"constitutional Git ancestry direct-child successor; wall timestamp informational; no backdating; existing candidate/grant history preserved"

## canonical_decision_route

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

"After class acceptance, construct a separate frozen decision package: initial ref refs/heads/governance/q1-target-direction-0001 absent; later exact immutable successor refs identified in each signed proposal; index at governance/target-directions/q1/index.json must bind prior effective direction and immutable refs. Require absent-ref CAS and fresh readback; conflicting same-predecessor successors deny reliance until governed resolution. No overwrite or current-release ref use."

## canonicalization

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

"Sorted compact ASCII-escaped JSON UTF-8 plus one LF; no floats/duplicate keys; detached minisign signatures; distinct class-extension and direction domains; raw frozen decision hash preserves its exact original bytes."

## historical

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

"NO_HISTORICAL_BACKDATING; direction does not assert historical participation or historical authority"

## future_path

Implementations MUST enforce the following candidate rule upon separate governed class acceptance:

[
  "accept/publish this class",
  "verify canonical class effectiveness",
  "construct wrapper over exact frozen38b decision and unchanged DAG",
  "obtain valid submitter sponsorship and Root direction signature",
  "publish/readback decision and verify50f still current",
  "follow first frozen DAG prerequisite"
]

## Non-promotion

{
  "id": "everarcade.target-direction.non-promotion.v1",
  "only_effect": "intended successor direction subject to separately governed prerequisites",
  "forbidden_effects": [
    "current-release mutation",
    "production manifest mutation",
    "50f supersession",
    "38b production currentness",
    "production attestation issuance",
    "prerequisite waiver",
    "Q1 acceptance/retargeting",
    "candidate/rev9 mutation",
    "reviewer administration",
    "authority delegation"
  ],
  "class_acceptance_activates_decisions": false,
  "new_production_power_count": 0,
  "frozen_decision_effective": false
}

## Rationale (nonnormative)

A new class separates direction from production transitions. Two existing distinct roles sponsor and authenticate direction, while Root amendment authority alone adopts this extension. No reviewer or production powers are introduced.
