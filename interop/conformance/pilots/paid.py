from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace
from threading import Lock

@dataclass(frozen=True)
class Payment:
    id: str = "payment-1"
    network: str = "synthetic"
    issuer: str = "issuer"
    asset: str = "credit"
    destination: str = "treasury"
    reference: str = "quote"
    amount: int = 0
    status: str = "validated"
    time: int = 1

class Session:
    def __init__(self, price, expiry):
        self.price, self.expiry = price, expiry
        self.lock = Lock()
        self.balance = 0
        self.revision = 0
        self.journal = {}
        self.unmatched = []
        self.posted = self.entered = self.revoked = False

    def observe(self, payment):
        with self.lock:
            if self.posted:
                return False
            if (payment.status != "validated" or not 0 <= payment.time <= self.expiry
                or payment != replace(Payment(), id=payment.id, time=payment.time,
                                      amount=self.price)):
                self.unmatched.append(payment)
                return False
            self.journal[payment.id] = payment.amount
            self.balance += payment.amount
            self.revision += 1
            self.posted = True
            return True

    def join(self, scope):
        with self.lock:
            if scope != "world:enter" or not self.posted or self.entered or self.revoked:
                return False
            self.entered = True
            return True

    def debit(self, key, amount, approval_revision, *, refund=False):
        with self.lock:
            if (key in self.journal or approval_revision != self.revision or
                    not 0 < amount <= self.balance or (refund and not self.posted)):
                return False
            self.journal[key] = -amount
            self.balance -= amount
            self.revision += 1
            if refund and self.balance == 0:
                self.revoked = True
            return True

def paid(values):
    price, expiry, refund = (values[k] for k in ("price", "expiry", "refund"))
    good = Payment(amount=price)

    session = Session(price, expiry)
    assert session.observe(good) and session.join("world:enter")
    assert session.journal == {good.id: price}
    assert not session.join("world:enter")

    session = Session(price, expiry)
    with ThreadPoolExecutor(max_workers=8) as pool:
        assert sum(pool.map(session.observe, [good] * 16)) == 1
        assert sum(pool.map(session.join, ["world:enter"] * 16)) == 1
    assert session.journal == {good.id: price}

    session = Session(price, expiry)
    mismatches = {"network": "other", "issuer": "other", "asset": "other",
                  "destination": "other", "reference": "other", "amount": price + 1}
    wrong = [replace(good, **{key: val}) for key, val in mismatches.items()]
    assert all(not session.observe(p) for p in wrong)
    assert session.unmatched == wrong and not session.journal and not session.join("world:enter")

    session = Session(price, expiry)
    held = [replace(good, status="pending"), replace(good, status="ambiguous"),
            replace(good, time=expiry + 1)]
    assert all(not session.observe(p) for p in held)
    assert session.unmatched == held and not session.join("world:enter")
    assert session.observe(replace(good, time=expiry))

    with ThreadPoolExecutor(max_workers=8) as pool:
        outcomes = list(pool.map(lambda n: session.debit(f"spend-{n}", price, 1), range(16)))
    assert sum(outcomes) == 1 and session.balance == 0
    assert not session.debit("stale", 1, 1)
    assert not session.debit("insufficient", 1, session.revision)

    session = Session(price, expiry)
    assert session.observe(good)
    assert session.debit("partial-refund", refund, 1, refund=True)
    assert session.balance == price - refund and not session.revoked
    assert not session.debit("partial-refund", refund, 2, refund=True)
    assert session.debit("final-refund", price - refund, 2, refund=True)
    assert session.balance == sum(session.journal.values()) == 0
    assert session.revoked and not session.join("world:enter")
    return 6
