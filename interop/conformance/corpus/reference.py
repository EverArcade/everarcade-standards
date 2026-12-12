"""Small, synthetic state machines and validation decisions."""
from collections import Counter
from hashlib import sha256
import json
from threading import Lock


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def match(expected, supplied, fields):
    for field in fields:
        if field not in expected or field not in supplied or expected[field] != supplied[field]:
            return f"mismatch:{field}"
    return "accepted"


def freshness(current, observed, maximum):
    return "current" if 0 <= current - observed <= maximum else "stale"


class Once:
    def __init__(self):
        self.records = set()
        self.lock = Lock()

    def apply(self, key):
        with self.lock:
            if key in self.records:
                return "repeat"
            self.records.add(key)
            return "applied"


def actuation(state, interventions):
    applied = Once()
    result = state
    for tick, key, required, change in sorted(interventions):
        if result == required and applied.apply((tick, key)) == "applied":
            result += change
    return result


def effect(event, seen, replay):
    if event["id"] in seen:
        return "repeat"
    seen.add(event["id"])
    if event["kind"] == "intent" and not replay:
        return "pending"
    return "recorded"


def restore(checkpoint, journal, active_epoch):
    if checkpoint["epoch"] != active_epoch:
        return "stale-writer"
    first = checkpoint["position"] + 1
    if [position for position, _ in journal] != list(range(first, first + len(journal))):
        return "incomplete-history"
    return checkpoint["value"] + sum(value for _, value in journal)


def analysis(rows, expected_ids):
    counts = Counter(key for key, _ in rows)
    if any(n > 1 for n in counts.values()):
        return "duplicate-sample"
    if set(counts) != set(expected_ids):
        return "incomplete-samples"
    return sum(value for _, value in rows), len(rows)


def reconcile(expected, attempts):
    if not set(attempts) <= set(expected):
        return "unexpected-replicate"
    return {key: attempts.get(key, "missing") for key in expected}


def game_result(status, scores):
    if status != "complete":
        return status
    if scores[0] == scores[1]:
        return "draw"
    return "left" if scores[0] > scores[1] else "right"


def schedule(queue):
    return [key for tick, sequence, key in sorted(queue)]


def model_check(expected, observed, tolerance, benchmark):
    if not benchmark:
        return "replay-only"
    return "agreement" if abs(expected - observed) <= tolerance else "outside-tolerance"


def inheritance(parents, parent, rule, active_rule, seed):
    if rule != active_rule or parent not in parents:
        return "refused"
    return parents[parent] + seed % 2


def ecosystem(events, reserve):
    live = set()
    for kind, key, units in events:
        if kind == "birth" and units <= reserve and key not in live:
            reserve -= units
            live.add(key)
        elif kind == "remove" and key in live:
            live.remove(key)
            reserve += units
    return sorted(live), reserve


def population(live, parents):
    if not live:
        return 0, "no-survivors"
    return len(live), "complete" if all(entity in parents for entity in live) else "incomplete"


def move(state, signal):
    transitions = {("source", "lock"): "locked", ("locked", "timeout"): "reconcile",
                   ("locked", "confirmed"): "destination",
                   ("reconcile", "confirmed"): "destination",
                   ("reconcile", "refused"): "source"}
    return transitions.get((state, signal), state)


def authority(statement, context, policy):
    binding = match(context, statement, ("purpose", "audience", "world", "epoch"))
    if binding != "accepted":
        return binding
    if statement["algorithm"] not in policy["algorithms"]:
        return "algorithm-refused"
    return "accepted" if statement["key"] in policy["active_keys"] else "key-refused"


def admit(grant, requested_scope, time, redeemed):
    if grant["scope"] != requested_scope:
        return "wrong-scope"
    if time >= grant["expiry"]:
        return "expired"
    if grant.get("superseded", False):
        return "superseded"
    return redeemed.apply(grant["id"])


def approval(intent, approved, now):
    if now >= approved["expiry"]:
        return "expired"
    return match(approved, intent, ("action", "scope", "payload"))


def privacy(record, allowed):
    return {key: record[key] for key in sorted(record.keys() & allowed)}
