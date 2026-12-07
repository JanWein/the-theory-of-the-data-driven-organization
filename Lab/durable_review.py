from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory


SCENARIOS = ("normal", "lost-ack", "stale-approval", "unresolved", "absent")


@dataclass(frozen=True)
class Intent:
    key: str
    artifact: str
    audience: str
    purpose: str

    @property
    def fingerprint(self) -> str:
        data = (self.key, self.artifact, self.audience, self.purpose)
        encoded = json.dumps(data, ensure_ascii=False).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True)
class Approval:
    fingerprint: str
    expires_at: int

    def covers(self, intent: Intent, now: int) -> bool:
        return intent.fingerprint == self.fingerprint and now < self.expires_at


class LocalReviewQueue:
    """A synthetic destination with its own local committed state."""

    def __init__(self, path: Path):
        self.path = path
        with closing(sqlite3.connect(path)) as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS reviewed (
                    intent_key TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, receipt TEXT NOT NULL
                )
            """)
            db.commit()

    def find(self, intent: Intent) -> str | None:
        with closing(sqlite3.connect(self.path)) as db:
            record = db.execute(
                "SELECT fingerprint, receipt FROM reviewed WHERE intent_key = ?", (intent.key,)
            ).fetchone()
        if record is None:
            return None
        fingerprint, receipt = record
        if fingerprint != intent.fingerprint:
            raise ValueError("Intent key belongs to a different revision")
        return receipt

    def submit(self, intent: Intent, approval: Approval, now: int) -> str:
        if not approval.covers(intent, now):
            raise PermissionError("The reviewed internal proposal changed or approval expired")
        receipt = f"receipt:{intent.key}"
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "INSERT INTO reviewed VALUES (?, ?, ?) ON CONFLICT(intent_key) DO NOTHING",
                (intent.key, intent.fingerprint, receipt),
            )
        return self.find(intent)

    def accepted_count(self) -> int:
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT COUNT(*) FROM reviewed").fetchone()[0]


def run_fixture(scenario: str, folder: Path) -> dict:
    path = folder / "queue.sqlite"
    queue = LocalReviewQueue(path)
    original = Intent("review-08", "rev-1", "repair-review", "include-in-recommendation")
    approval = Approval(original.fingerprint, expires_at=6)
    intent = original

    if scenario == "stale-approval":
        intent = Intent(original.key, "rev-2", original.audience, original.purpose)
    if scenario in ("normal", "lost-ack", "unresolved"):
        initial_receipt = queue.submit(intent, approval, now=2)
    else:
        initial_receipt = None

    # A worker restart loses RAM. The immutable intent and its status are the checkpoint.
    checkpoint = folder / "checkpoint.json"
    acknowledgement = initial_receipt if scenario == "normal" else None
    status = "confirmed" if acknowledgement else "pending"
    checkpoint.write_text(json.dumps({
        "intent": vars(intent), "approval": vars(approval), "status": status,
        "receipt": acknowledgement,
    }), encoding="utf-8")
    stored = json.loads(checkpoint.read_text(encoding="utf-8"))
    intent = Intent(**stored["intent"])
    approval = Approval(**stored["approval"])
    queue = LocalReviewQueue(path)

    if stored["status"] == "confirmed":
        disposition = "confirmed"
        receipt = stored["receipt"]
    elif scenario == "unresolved":
        # The worker cannot see the authoritative destination state in this fixture.
        disposition, receipt = "paused-for-resolution", None
    else:
        receipt = queue.find(intent)
        if receipt is not None:
            disposition = "recovered-original-receipt"
        elif not approval.covers(intent, now=4):
            disposition = "updated-proposal-needs-review"
        else:
            receipt = queue.submit(intent, approval, now=4)
            disposition = "submitted-same-intent"

    # The fixture reviewer may inspect the local destination even when the worker cannot.
    return {
        "disposition": disposition, "receipt": receipt,
        "accepted_items_test_oracle": queue.accepted_count(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Offline fixtures for a local review queue")
    parser.add_argument("--case", choices=(*SCENARIOS, "all"), default="all")
    args = parser.parse_args()
    scenarios = SCENARIOS if args.case == "all" else (args.case,)
    result = {}
    for scenario in scenarios:
        with TemporaryDirectory(prefix="book-review-fixture-") as directory:
            result[scenario] = run_fixture(scenario, Path(directory))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
