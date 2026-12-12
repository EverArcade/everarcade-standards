from twin import Event, Twin


def obs(key, time, value, **kwargs):
    return Event("observation", key, time, value=value, **kwargs)

def replay(events, **policy):
    twin = Twin(**policy)
    trace = [(twin.apply(e), twin.checkpoint()) for e in events]
    return twin, trace

def duplicate_control(trace):
    if trace[1][1][0]["history"] != trace[0][1][0]["history"]:
        raise AssertionError("duplicate changed authoritative history")

def cases():
    feed = [obs("evt-001", 100, 42.5), obs("evt-002", 350, 43.1),
            obs("evt-003", 600, 44.0), obs("evt-004", 900, 44.8),
            Event("clock", "edge", 1400), Event("clock", "expiry", 1401)]
    _, first = replay(feed)
    _, second = replay(tuple(feed))
    assert first == second
    assert [(s["watermark"], s["status"]) for _, (s, _) in first[-2:]] == [
        (900, "fresh"), (900, "stale")]
    yield 32, "Corrected stale boundary to 1401 ms for strict expiry and used Celsius."

    _, trace = replay([obs("start", 1000, 22.4), Event("clock", "gap", 8000)],
                      freshness=5000)
    stale = trace[-1][1][0]
    assert (stale["watermark"], stale["status"]) == (1000, "stale")
    assert Twin().checkpoint()[0]["status"] == "incomplete"
    yield 33, "Made the missing sample an explicit clock-only event."

    delivered = obs("0042", 4800, 22.6)
    events = [delivered, delivered, obs("0040", 3800, 22.1),
              obs("within-window", 4500, 22.2), obs("0043", 5300, 22.8)]
    twin, trace = replay(events)
    duplicate_control(trace)
    assert [row[0] for row in trace] == ["accepted", "duplicate", "too_late", "late", "accepted"]
    assert trace[3][1][0]["watermark"] == 4800
    assert [event.key for event in twin.history] == ["0042", "0040", "within-window", "0043"]
    assert twin.history[1].source == "sensor" and twin.history[1].time == 3800
    assert (twin.watermark, twin.value) == (5300, 22.8)
    _, broken = replay(events, deduplicate=False)
    try:
        duplicate_control(broken)
    except AssertionError as error:
        mutation = str(error)
    else:
        raise AssertionError("duplicate mutation survived")
    yield 34, "Applied 500 ms policy to the out-of-window sample and added an in-window control.", mutation

    events = [obs("obs-001", 5000, 22.4), obs("obs-002", 12000, 22.6),
              Event("correction", "corr-001", 18000, value=21.9, target="obs-001"),
              obs("obs-003", 25000, 22.1)]
    twin, trace = replay(events, freshness=30000)
    after = trace[2][1][0]
    assert (after["watermark"], after["value"]) == (12000, 21.9)
    assert (twin.history[0].value, twin.history[2].target) == (22.4, "obs-001")
    assert (twin.watermark, twin.value) == (25000, 22.1)
    assert trace == replay(events, freshness=30000)[1]
    yield 35, "Checked correction at the prior watermark and checked the later observation separately."

    events = [obs("valid", 1000, 310.15, source="sensor-grid-A7", unit="K"),
              obs("wrong-source", 2000, 295, source="sensor-grid-B3", unit="K"),
              obs("wrong-unit", 3000, 72.5, source="sensor-grid-A7", unit="F"),
              obs("wrong-channel", 5000, 42, source="sensor-grid-A7", unit="K", channel="unknown")]
    _, trace = replay(events, source="sensor-grid-A7", unit="K")
    assert [row[0] for row in trace] == ["accepted"] + ["quarantined"] * 3
    assert all((s["watermark"], s["value"], len(s["history"])) == (1000, 310.15, 1)
               for _, (s, _) in trace)
    yield 36, "Encoded the valid control and three refusals with explicit fields."

    events = [obs("initial", 0, 22), Event("prediction", "p", 1000),
              Event("command", "c", 2000), Event("ack", "a", 3500, target="c"),
              obs("updated", 4000, 23)]
    twin, trace = replay(events)
    assert [s["watermark"] for _, (s, _) in trace] == [0, 0, 0, 0, 4000]
    assert [e.kind for e in twin.history] == ["observation", "prediction", "command", "ack", "observation"]
    assert twin.effects_dispatched == 0 and trace == replay(events)[1]
    yield 37, "Supplied explicit initial and final observations and checked type separation."

def check_sensor(temperature):
    baseline = list(cases())
    events = [Event("observation", "first", 100, value=temperature),
              Event("observation", "first", 100, value=temperature),
              Event("clock", "expiry", 601)]
    twin = Twin()
    assert [twin.apply(event) for event in events] == ["accepted", "duplicate", "clock"]
    state, _ = twin.checkpoint()
    assert (state["value"], state["watermark"], state["status"]) == (temperature, 100, "stale")
    assert len(state["history"]) == 1
    return {"baseline_passed": len(baseline),
            "generated_passed": 1, "duplicate_negative_control": "caught"}
