"""Checks on the committed saturation audit and its decision rules.

Regenerating the audit needs a Benchmark Radar v0.16.0 checkout; these tests
read only the committed JSON and the script's pure helpers, so they run without
one. Run `python scripts/saturation_audit.py <checkout> --check` for the
byte-for-byte comparison.
"""

import json
import sys
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PAPER / "scripts"))

from saturation_audit import (
    RELEASE,
    RELEASE_COMMIT,
    _claim_recommendation,
    _selected_protocol_series,
)

AUDIT = json.loads(
    (PAPER / "evidence/saturation-audit.json").read_text(encoding="utf-8")
)
ROWS = {row["benchmark_id"]: row for row in AUDIT["benchmarks"]}


def test_audit_is_pinned_to_the_frozen_release():
    assert AUDIT["sources"]["release"] == RELEASE
    assert AUDIT["sources"]["software_commit"] == RELEASE_COMMIT


def test_audit_separates_raw_and_repeated_protocol_evidence():
    assert AUDIT["schema_version"] == 2
    assert AUDIT["benchmark_count"] == len(ROWS) == 8
    summary = AUDIT["summary"]
    assert summary["raw_best_repeated"] + summary["raw_best_isolated"] == 8
    assert summary["repeated_setup_available"] + summary["repeated_setup_unknown"] == 8
    assert all(row["recommended_wording"] for row in ROWS.values())


def test_claim_recommendations_follow_the_predeclared_rule():
    assert (
        _claim_recommendation(raw_best_repeated=True, repeated_headroom=20.0)
        == "retain"
    )
    assert (
        _claim_recommendation(raw_best_repeated=False, repeated_headroom=None)
        == "qualify"
    )
    assert (
        _claim_recommendation(raw_best_repeated=False, repeated_headroom=4.0)
        == "qualify"
    )
    assert (
        _claim_recommendation(raw_best_repeated=False, repeated_headroom=6.0)
        == "replace"
    )


def test_committed_recommendations_match_the_rule():
    for row in ROWS.values():
        expected = _claim_recommendation(
            raw_best_repeated=row["raw_best_stratum"]["connectable"],
            repeated_headroom=row["repeat_controlled_headroom"],
        )
        assert row["recommendation"] == expected


def test_unjoinable_observations_are_explicitly_excluded():
    for row in ROWS.values():
        if row["selected_repeated_series"] is None:
            assert len(row["exclusions"]) == len(row["score_ids"])
            assert all(
                "no instrument+protocol" in item["reason"] for item in row["exclusions"]
            )


def test_selected_repeated_evidence_keeps_its_scope_limit():
    for row in ROWS.values():
        selected = row["selected_repeated_series"]
        if selected is not None:
            assert selected["dated_points"] >= 2
            assert "paired comparison" in row["uncertainty"][-1]


def test_lower_is_better_selects_the_lowest_series_best():
    def series(value: float, key: str) -> dict:
        return {
            "connectable": True,
            "dated_points": 2,
            "point_count": 2,
            "last_reported_at": "2026-08-01",
            "instrument": key,
            "protocol": "p",
            "points": [
                {
                    "value": value,
                    "reported_at": "2026-08-01",
                    "observation_id": key,
                    "organization": key,
                    "model": key,
                }
            ],
        }

    record = {
        "direction": "lower_is_better",
        "series": [series(9.0, "weak"), series(3.0, "strong")],
    }
    assert _selected_protocol_series(record)["instrument"] == "strong"
