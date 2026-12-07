"""Deterministic teaching simulation. Uses only synthetic data and no outside services."""

import argparse
import hashlib
import json


CASES = {
    "partial-acceptance": {
        "case_id": "UF-101", "authorized": True, "ordered": 12,
        "accepted": 8, "observed": 12, "pending_request": False,
    },
    "already-requested": {
        "case_id": "UF-102", "authorized": True, "ordered": 12,
        "accepted": None, "observed": None, "pending_request": True,
    },
    "missing-evidence": {
        "case_id": "UF-103", "authorized": True, "ordered": 12,
        "accepted": None, "observed": None, "pending_request": False,
    },
    "restricted-source": {
        "case_id": "UF-104", "authorized": False, "ordered": 12,
        "accepted": 8, "observed": None, "pending_request": False,
    },
}


def digest(draft):
    payload = json.dumps(draft, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def investigate(fixture, review="pending", ignore_pending_request=False):
    if not fixture["authorized"]:
        return {"route": "insufficient-authority", "trace": ["case-grant-denied"]}

    case_id = fixture["case_id"]
    evidence = {
        "order": {"source": f"{case_id}/order-v1", "approved_units": fixture["ordered"]},
        "receipt": {
            "source": f"{case_id}/receipt-v1",
            "accepted_units": fixture["accepted"],
        },
        "estimate": {
            "source": f"{case_id}/estimate-p1",
            "verified_units": fixture["observed"],
        },
        "correspondence": {
            "source": f"{case_id}/correspondence-v1",
            "request_pending": fixture["pending_request"],
        },
    }
    result = {
        "case": case_id, "scope": "synthetic investigation and recommendation only",
        "evidence": evidence, "trace": ["case-grant-accepted", "reviewed-evidence"],
    }
    accepted = fixture["accepted"]
    if accepted is not None and accepted < fixture["ordered"]:
        return result | {"route": "internal-reconciliation"}
    if fixture["pending_request"] and not ignore_pending_request:
        return result | {"route": "wait-for-evidence"}
    if fixture["observed"] is not None:
        return result | {"route": "document-verified-for-review"}

    draft = {
        "recipient_class": "approved-repair-partner",
        "subject": f"Clarification for request {case_id}",
        "body": f"Could you provide a legible itemized copy for request {case_id}?",
    }
    review_record = {
        "status": review,
        "draft_sha256": digest(draft),
        "permitted_effect": "include exact draft in manual recommendation",
    }
    return result | {
        "route": "clarification-review",
        "proposed_draft": draft if review == "pending" else None,
        "approved_recommendation": draft if review == "approve" else None,
        "review": review_record,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=["all", *CASES], default="all")
    parser.add_argument("--review", choices=("pending", "approve", "reject"), default="pending")
    parser.add_argument("--compare", action="store_true", help="Compare a weaker scripted policy.")
    arguments = parser.parse_args()
    cases = CASES if arguments.case == "all" else {arguments.case: CASES[arguments.case]}

    standard = {
        name: investigate(fixture, review=arguments.review)
        for name, fixture in cases.items()
    }
    report = {"fixture_mode": "scripted-offline", "standard": standard}
    if arguments.compare:
        report["ignores_pending_request"] = {
            name: investigate(fixture, review=arguments.review, ignore_pending_request=True)
            for name, fixture in cases.items()
        }
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
