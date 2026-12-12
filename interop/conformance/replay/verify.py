"""Execute fixed synthetic vectors and print evidence."""
import hashlib
import json
from pathlib import Path

from reference import Journal, check_replay, check_witness, load_scenario

ROOT = Path(__file__).resolve().parent
SPEC = json.loads((ROOT / "source.json").read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


results = []


def expect(module, name, observed, expected):
    if observed != expected:
        raise SystemExit(f"{module}/{name}: expected {expected!r}; got {observed!r}")
    results.append({"module": module, "case": name, "result": "PASS"})


def main():
    for module, field in SPEC["module_sha256"].items():
        if digest(ROOT.parent.parent / "modules" / f"{module}.md") != field:
            raise SystemExit(f"Source pin mismatch: {module}")

    accepted = ("one", "fixture-controller", 5)
    refused = ("two", "other", 8)
    journal = Journal()
    expect("commands", "committed-position", journal.submit(*accepted), ("committed", 0))
    expect("commands", "refused-position", journal.submit(*refused), ("refused", 1))
    expect("commands", "duplicate-receipt", journal.submit(*accepted), ("committed", 0))
    expect("commands", "changed-payload", journal.submit("one", "fixture-controller", 6),
           ("key-conflict", None))
    expect("commands", "no-second-effect", (journal.balance, len(journal.entries)), (5, 2))

    # This expected digest is computed from independently specified canonical bytes.
    expected = hashlib.sha256(
        b'{"balance":5,"entries":[["one","fixture-controller",5,"committed"],["two","other",8,"refused"]]}'
    ).hexdigest()
    expect("evidence", "replay-matches", check_replay([accepted, refused], 0, expected), "match")
    expect("evidence", "altered-input", check_replay(
        [("one", "fixture-controller", 6), refused], 0, expected), "commitment-mismatch")
    expect("evidence", "missing-prefix", check_replay([refused], 1, expected), "incomplete-history")
    expect("evidence", "current-witness", check_witness("world-a", "world-a", 90, 100, 10), "current")
    expect("evidence", "stale-witness", check_witness("world-a", "world-a", 89, 100, 10), "stale")
    expect("evidence", "wrong-subject", check_witness("world-a", "world-b", 100, 100, 10), "wrong-subject")

    declaration = {"scenario": "demo", "package": "fixture-1", "objective": "finish",
                   "ruleset": "rules-a", "parameter_schema": "schema-a"}
    expect("scenario", "matching-bindings", load_scenario(declaration, "rules-a", "schema-a"),
           ("demo", "fixture-1", "finish"))
    expect("scenario", "changed-ruleset", load_scenario(declaration, "rules-b", "schema-a"),
           "changed-ruleset")
    expect("scenario", "incompatible-schema", load_scenario(declaration, "rules-a", "schema-b"),
           "incompatible-parameters")

    print(json.dumps(dict(SPEC, scope="synthetic semantic reference",
                          implementation_sha256={p: digest(ROOT / p) for p in ("reference.py", "verify.py")},
                          results=results), indent=2))


if __name__ == "__main__":
    main()
