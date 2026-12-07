import json
import subprocess
import sys

from build_book import ROOT


def lab():
    def run_lab(*args):
        process = subprocess.run(
            [sys.executable, str(ROOT / "Lab" / "governed_review.py"), *args],
            capture_output=True, check=True, encoding="utf-8", timeout=10,
        )
        return json.loads(process.stdout)
    trials = run_lab("--case", "all", "--compare")
    normal = trials["standard"]
    assert normal["partial-acceptance"]["route"] == "internal-reconciliation"
    assert normal["already-requested"]["route"] == "wait-for-evidence"
    assert normal["missing-evidence"]["route"] == "clarification-review"
    assert set(normal["restricted-source"]) == {"route", "trace"}
    assert trials["ignores_pending_request"]["already-requested"]["route"] == "clarification-review"
    approved = run_lab("--case", "missing-evidence", "--review", "approve")["standard"]["missing-evidence"]
    rejected = run_lab("--case", "missing-evidence", "--review", "reject")["standard"]["missing-evidence"]
    assert approved["approved_recommendation"]["recipient_class"] == "approved-repair-partner"
    assert rejected["approved_recommendation"] is None
    assert approved["review"]["draft_sha256"] == rejected["review"]["draft_sha256"]
    print("Offline lab: four fixture paths, policy comparison, proposal approval, and rejection verified.")


def durable_lab() -> None:
    output = subprocess.run(
        [sys.executable, "-B", str(ROOT / "Lab" / "durable_review.py"), "--case", "all"],
        capture_output=True, check=True, encoding="utf-8", timeout=15,
    )
    cases = json.loads(output.stdout)
    expected = {
        "normal": ("confirmed", 1),
        "lost-ack": ("recovered-original-receipt", 1),
        "stale-approval": ("updated-proposal-needs-review", 0),
        "unresolved": ("paused-for-resolution", 1),
        "absent": ("submitted-same-intent", 1),
    }
    assert set(cases) == set(expected)
    for name, (disposition, count) in expected.items():
        assert cases[name]["disposition"] == disposition, name
        assert cases[name]["accepted_items_test_oracle"] == count, name
    assert cases["stale-approval"]["receipt"] is None and cases["unresolved"]["receipt"] is None
    assert cases["lost-ack"]["receipt"] == cases["normal"]["receipt"]
    print("Durability lab: five local fixture dispositions and recorded destination effects verified.")
