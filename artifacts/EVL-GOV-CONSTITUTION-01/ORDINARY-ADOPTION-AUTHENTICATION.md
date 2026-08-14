# Ordinary Adoption Authentication

Candidate method: the delegated Accepting Authority signs a canonical payload binding decision, subject/version/fingerprint, actor, namespace, repository, and effective authority record using `evl-gov-03.minisign-ed25519/v1`. A verifier resolves the active public key, checks scope and status, and verifies the signature. This becomes operative only after founding delegation.

