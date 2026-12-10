# Treasury policy and accounting

**Lifecycle** Candidate Standard  
**Module key** `treasury-policy-accounting`  
**Revision** `0.1.0-candidate.1`  
**Dependencies** [Authority](authority.md), [Governance](governance.md), [Settlement](settlement.md), [External effects](effects.md)

## Proposed contract

Bind each treasury to its controlling world or organization, versioned policy, account and asset identifiers, and authority epochs. Declare authorized collection destinations, spending categories, budgets, per-action and aggregate limits, reserves, approvals, role separation and rotation. Amounts use exact integer quantities under an explicit asset scale. Apply approvals to the exact intent and policy revision with scope and expiry.

Record obligations, reservations, confirmed entries, fees, refunds and adjustments in a balanced journal per asset. Keep available, reserved and confirmed balances separately derivable. Atomically reserve funds before dispatch. Release or consume each reservation once under explicit outcome rules. Record unsettled, ambiguous or unmatched activity for reconciliation before retry or release. Use linked reversing or correcting journal entries and retain original history.

Bind entries to intent and external settlement evidence. Idempotency keys cover duplicate observations and retries. Reconcile journal and ledger balances against a named external account, asset and ledger position. Report differences and track their resolution. Signer changes follow the declared authority policy, and historical approvals remain verifiable under their recorded epochs.

This draft governs policy decisions and books. The settlement adapter supplies finality evidence and custody controls external keys.

## Evidence needed

Prove concurrent reservations cannot overspend. Reject out-of-policy or stale approvals. Reconcile a confirmed payment, fee and partial refund, deduplicate a repeated settlement observation, and produce an auditable difference for an unmatched transfer.

## Contribution

Implement the [paid world session pilot](../pilots.md#paid-world-session), then add a concurrent spend and partial-refund fixture to exercise the accounting rules.
