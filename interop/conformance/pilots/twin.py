from dataclasses import dataclass, asdict
import hashlib
import json

@dataclass(frozen=True)
class Event:
    kind: str
    key: str
    time: int
    source: str = "sensor"
    channel: str = "temp"
    unit: str = "C"
    value: float | None = None
    target: str | None = None

class Twin:
    def __init__(self, *, freshness=500, lateness=500, deduplicate=True,
                 source="sensor", unit="C"):
        self.freshness = freshness
        self.lateness = lateness
        self.deduplicate = deduplicate
        self.source = source
        self.unit = unit
        self.clock = 0
        self.watermark = None
        self.value = None
        self.history = []
        self.audit = []
        self.observations = {}
        self.effects_dispatched = 0

    def apply(self, event):
        if event.kind == "clock":
            if event.time < self.clock:
                raise ValueError("clock moved backwards")
            self.clock = event.time
            return "clock"
        if event.kind in ("prediction", "command", "ack"):
            self.history.append(event)
            return event.kind
        if event.kind not in ("observation", "correction"):
            raise ValueError(event.kind)
        if event.source != self.source or event.channel != "temp" or event.unit != self.unit:
            self.audit.append(("quarantined", event))
            return "quarantined"
        if event.key in self.observations and self.deduplicate:
            self.audit.append(("duplicate", event))
            return "duplicate"
        if event.kind == "correction":
            if event.target not in self.observations:
                raise ValueError("unknown correction target")
            self.value = event.value
            outcome = "correction"
        elif self.watermark is not None and event.time < self.watermark:
            distance = self.watermark - event.time
            outcome = "late" if distance <= self.lateness else "too_late"
        else:
            self.watermark, self.value = event.time, event.value
            outcome = "accepted"
        self.observations[event.key] = event
        self.history.append(event)
        self.audit.append((outcome, event))
        return outcome

    def checkpoint(self):
        status = ("incomplete" if self.watermark is None else
                  "stale" if self.clock - self.watermark > self.freshness else "fresh")
        state = {"watermark": self.watermark, "value": self.value, "status": status,
                 "clock": self.clock, "history": [asdict(e) for e in self.history],
                 "audit": [(outcome, asdict(e)) for outcome, e in self.audit]}
        digest = hashlib.sha256(json.dumps(state, sort_keys=True).encode()).hexdigest()
        return state, digest
