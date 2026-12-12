"""Synthetic semantics for ordered commands, replay evidence and scenarios."""
from hashlib import sha256
import json


def commitment(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


class Journal:
    def __init__(self):
        self.entries = []
        self.receipts = {}
        self.balance = 0

    def submit(self, key, actor, amount):
        request = (actor, amount)
        if key in self.receipts:
            original, receipt = self.receipts[key]
            return receipt if original == request else ("key-conflict", None)
        outcome = "committed" if actor == "fixture-controller" else "refused"
        receipt = (outcome, len(self.entries))
        self.receipts[key] = (request, receipt)
        self.entries.append((key, actor, amount, outcome))
        if outcome == "committed":
            self.balance += amount
        return receipt


def check_replay(inputs, first_position, expected):
    if first_position != 0:
        return "incomplete-history"
    journal = Journal()
    for request in inputs:
        journal.submit(*request)
    actual = commitment({"balance": journal.balance, "entries": journal.entries})
    return "match" if actual == expected else "commitment-mismatch"


def check_witness(subject, witnessed_subject, observed_at, now, max_age):
    if subject != witnessed_subject:
        return "wrong-subject"
    return "current" if 0 <= now - observed_at <= max_age else "stale"


def load_scenario(declaration, ruleset, parameter_schema):
    if declaration["ruleset"] != ruleset:
        return "changed-ruleset"
    if declaration["parameter_schema"] != parameter_schema:
        return "incompatible-parameters"
    return declaration["scenario"], declaration["package"], declaration["objective"]
