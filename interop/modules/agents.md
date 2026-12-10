# Agent and automation participation

**Lifecycle** Candidate Standard  
**Module key** `agents`  
**Revision** `0.1.0-candidate.1`  
**Profile** `extension`  
**Dependencies** [governance](governance.md), [effects](effects.md), [privacy](privacy.md)

## Proposed contract

Represent machine principals and explicit delegation scope, expiry, allowed actions and human approval requirements. Log intent provenance and bind approval to exact payload. Record external generated inputs before execution.

## Data exchanged

- principal and grant ID
- scope and expiry
- intent digest
- human approval and resulting receipt

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

An agent drafts an action and a human approves it separately. Scope change, expiry and duplicated effect are rejected or reconciled.

## Contribution entry point

Agent SDK authors: implement draft-to-human-submit fixture with least privilege.
