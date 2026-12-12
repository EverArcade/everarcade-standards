"""Fixed expectations for one or more semantic slices of each queued module."""
from concurrent.futures import ThreadPoolExecutor

from reference import (Once, actuation, admit, analysis, approval, authority, digest,
                       ecosystem, effect, freshness, game_result, inheritance, match,
                       model_check, move, population, privacy, reconcile, restore, schedule)


def cases():
    yield "actuation", "ordered-refusal-and-intervention", (
        actuation(5, [(2, "late", 7, 4), (1, "refused", 99, 100), (1, "valid", 5, 2)]), 11)
    intent = {"action": "move", "scope": "world-a", "payload": "p1"}
    approved = dict(intent, expiry=10)
    yield "agents", "exact-approval", (approval(intent, approved, 9), "accepted")
    yield "agents", "changed-action", (approval(dict(intent, scope="world-b"), approved, 9), "mismatch:scope")
    yield "agents", "expired-approval", (approval(intent, approved, 10), "expired")
    yield "alife-inheritance", "seeded-rule", (inheritance({"p": 2}, "p", "v1", "v1", 5), 3)
    yield "alife-inheritance", "missing-parent", (inheritance({}, "p", "v1", "v1", 5), "refused")
    yield "alife-inheritance", "wrong-rule", (inheritance({"p": 2}, "p", "v2", "v1", 5), "refused")
    yield "alife-organisms", "birth-remove-and-resource-reconcile", (
        ecosystem([("birth", "a", 2), ("birth", "b", 3), ("remove", "a", 2)], 8), (["b"], 5))
    yield "alife-populations", "extinct", (population([], {}), (0, "no-survivors"))
    yield "alife-populations", "lineage-gap", (population(["a", "b"], {"a": "p"}), (2, "incomplete"))

    context = {"purpose": "join", "audience": "world-a", "world": "world-a", "epoch": 1}
    issued = dict(context, algorithm="fixture-v1", key="old")
    historical = {"algorithms": {"fixture-v1"}, "active_keys": {"old"}}
    current = {"algorithms": {"fixture-v1"}, "active_keys": {"new"}}
    yield "authority", "purpose-binding", (authority(dict(issued, purpose="spend"), context, historical), "mismatch:purpose")
    yield "authority", "inactive-key", (authority(issued, context, current), "key-refused")
    yield "authority", "algorithm-pin", (authority(dict(issued, algorithm="older"), context, historical), "algorithm-refused")
    yield "authority", "historical-policy-selection", (authority(issued, context, historical), "accepted")

    expected = {"artifact": "a", "evidence": "receipt-7"}
    yield "conformance", "missing-named-evidence", (match(expected, {"artifact": "a"}, expected), "mismatch:evidence")
    yield "conformance", "wrong-artifact", (match(expected, dict(expected, artifact="b"), expected), "mismatch:artifact")
    checkpoint = {"position": 4, "epoch": 2, "value": 10}
    yield "continuity", "resume", (restore(checkpoint, [(5, 1), (6, 2)], 2), 13)
    yield "continuity", "missing-prefix", (restore(checkpoint, [(6, 2)], 2), "incomplete-history")
    yield "continuity", "stale-writer", (restore(checkpoint, [(5, 1)], 3), "stale-writer")
    yield "discovery", "expiry", (freshness(110, 99, 10), "stale")
    yield "discovery", "endpoint-mismatch", (match({"endpoint": "fixture:a"}, {"endpoint": "fixture:b"}, ("endpoint",)), "mismatch:endpoint")
    yield "education", "scope-and-audience", (
        match({"audience": "group-a", "scope": "learn"},
              {"audience": "group-b", "scope": "learn"}, ("audience", "scope")), "mismatch:audience")
    education = {"activity": "intro", "consent": False, "score": 9}
    yield "education", "withdrawn-export-omits-progress", (
        privacy(education, {"activity"} if not education["consent"] else {"activity", "score"}),
        {"activity": "intro"})
    seen = set()
    yield "effects", "offline-record-only", (effect({"kind": "intent", "id": "a"}, seen, True), "recorded")
    yield "effects", "duplicate-observation", (effect({"kind": "observation", "id": "a"}, seen, True), "repeat")
    yield "effects", "live-intent-pending", (effect({"kind": "intent", "id": "b"}, seen, False), "pending")
    run = {"units": "C", "seed": 7, "intervention": "none"}
    yield "experiments", "identity-order-independent", (digest(run), digest({"seed": 7, "intervention": "none", "units": "C"}))
    yield "experiments", "changed-intervention", (digest(dict(run, intervention="new")) != digest(run), True)
    yield "experiments", "changed-units", (digest(dict(run, units="K")) != digest(run), True)

    for status, scores, expected in (("complete", (2, 2), "draw"), ("complete", (2, 1), "left"),
                                      ("cancelled", (2, 1), "cancelled"), ("partial", (2, 1), "partial")):
        yield "game-results", f"{status}-{expected}", (game_result(status, scores), expected)
    cursor = {"session": "match-a", "position": 7, "seat": "blue"}
    yield "game-session", "resume-same-seat", (match(cursor, dict(cursor), cursor), "accepted")
    yield "game-session", "resume-wrong-seat", (match(cursor, dict(cursor, seat="red"), cursor), "mismatch:seat")
    vote = {"kind": "navigation", "role": "reader"}
    yield "governance", "navigation-no-vote", (match({"kind": "verified-vote"}, vote, ("kind",)), "mismatch:kind")
    yield "governance", "wrong-role", (match({"role": "approver"}, vote, ("role",)), "mismatch:role")
    yield "hosting", "wrong-artifact", (match({"artifact": "a", "runtime": "v1"}, {"artifact": "b", "runtime": "v1"}, ("artifact", "runtime")), "mismatch:artifact")
    yield "hosting", "incompatible-runtime", (match({"runtime": "v1"}, {"runtime": "v2"}, ("runtime",)), "mismatch:runtime")
    yield "model-observation", "aggregate", (analysis([("a", 2), ("b", 4)], ["a", "b"]), (6, 2))
    yield "model-observation", "missing", (analysis([("a", 2)], ["a", "b"]), "incomplete-samples")
    yield "model-observation", "duplicate", (analysis([("a", 2), ("a", 4)], ["a", "b"]), "duplicate-sample")
    yield "model-run", "replicate-reconciliation", (reconcile(("a", "b", "c"), {"a": "complete", "b": "failed"}), {"a": "complete", "b": "failed", "c": "missing"})
    yield "model-run", "unexpected-replicate", (reconcile(("a",), {"b": "complete"}), "unexpected-replicate")
    geometry = {"units": "m", "coordinates": "cartesian"}
    yield "model-state", "wrong-unit", (match(geometry, dict(geometry, units="cm"), geometry), "mismatch:units")
    yield "model-state", "wrong-coordinate", (match(geometry, dict(geometry, coordinates="polar"), geometry), "mismatch:coordinates")
    yield "model-validation", "numerical-agreement", (model_check(10, 11, 1, True), "agreement")
    yield "model-validation", "outside-tolerance", (model_check(10, 12, 1, True), "outside-tolerance")
    yield "model-validation", "replay-only", (model_check(10, 10, 1, False), "replay-only")
    yield "observability", "late-metric", (freshness(20, 9, 10), "stale")
    yield "observability", "future-metric", (freshness(20, 21, 10), "stale")

    grant = {"scope": "world-a:join", "id": "one", "expiry": 10}
    redeemed = Once()
    with ThreadPoolExecutor(max_workers=8) as pool:
        outcomes = list(pool.map(lambda _: admit(grant, "world-a:join", 9, redeemed), range(16)))
    yield "passport", "one-redemption", (outcomes.count("applied"), 1)
    yield "passport", "wrong-scope", (admit(grant, "world-b:join", 9, redeemed), "wrong-scope")
    yield "passport", "expired", (admit(grant, "world-a:join", 10, redeemed), "expired")
    yield "passport", "superseded", (admit(dict(grant, superseded=True), "world-a:join", 9, Once()), "superseded")
    item = {"identity": "toy:item", "origin": "world-a", "issuer": "issuer-a", "type": "toy:item-v1"}
    yield "portable-state", "identity-origin-preserved", (match(item, dict(item), item), "accepted")
    yield "portable-state", "unknown-required-type", (match(item, dict(item, type="unknown"), item), "mismatch:type")
    yield "portable-state", "invalid-issuer", (match(item, dict(item, issuer="other"), item), "mismatch:issuer")
    portal = {"destination": "world-b", "scope": "visit"}
    yield "portal", "altered-scope", (match(portal, dict(portal, scope="spend"), portal), "mismatch:scope")
    yield "portal", "stale-destination", (freshness(100, 69, 30), "stale")
    presentation = {"scene": "synthetic-lobby", "coordinates": "cartesian", "license": "fixture"}
    yield "presentation", "coordinate-binding", (
        match(presentation, dict(presentation, coordinates="polar"), presentation), "mismatch:coordinates")
    yield "presentation", "license-binding", (
        match(presentation, dict(presentation, license="other"), presentation), "mismatch:license")
    row = {"world": "a", "wallet": "synthetic", "nft": "synthetic", "email": "synthetic"}
    yield "privacy", "public-export-allowlist", (privacy(row, {"world"}), {"world": "a"})
    queued = [(4, 2, "later"), (4, 1, "first"), (5, 0, "last")]
    yield "schedule", "equal-time-order", (schedule(queued), ["first", "later", "last"])
    yield "schedule", "restart-order", (schedule(list(reversed(queued))), ["first", "later", "last"])
    session = {"world": "a", "audience": "client", "position": 8, "profile": "v1"}
    yield "session", "stale-cursor", (match(session, dict(session, position=7), session), "mismatch:position")
    yield "session", "wrong-audience", (match(session, dict(session, audience="other"), session), "mismatch:audience")
    yield "session", "unsupported-profile", (match(session, dict(session, profile="v2"), session), "mismatch:profile")
    state = move(move("source", "lock"), "timeout")
    yield "transfer", "timeout-requires-reconciliation", (state, "reconcile")
    yield "transfer", "retry-does-not-unlock", (move(state, "lock"), "reconcile")
    yield "transfer", "duplicate-confirmation", (move(move(state, "confirmed"), "confirmed"), "destination")
    bridge = {"network": "fixture-net", "direction": "in", "message": "one"}
    yield "xahau", "wrong-network", (match(bridge, dict(bridge, network="other"), bridge), "mismatch:network")
    messages = Once()
    scope = lambda direction: (bridge["network"], direction, bridge["message"])
    yield "xahau", "direction-scoped-deduplication", (
        [messages.apply(scope(direction)) for direction in ("in", "in", "out")],
        ["applied", "repeat", "applied"])
