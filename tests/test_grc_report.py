import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import grc_report as g  # noqa: E402


def test_repo_data_is_valid():
    assert g.validate(g.read(g.GAP), g.read(g.RISK)) == []


def test_bands():
    assert [g.band(s) for s in (3, 6, 12, 16, 20, 25)] == ["Low", "Medium", "High", "High", "Critical", "Critical"]


def test_validator_rejects_bad_risks():
    base = {"id": "R-X", "likelihood": "2", "impact": "2", "residual_likelihood": "4", "residual_impact": "4",
            "treatment": "Accept", "owner": ""}
    errs = "\n".join(g.validate([], [base, dict(base)]))
    assert "residual risk (16) above inherent (4)" in errs
    assert "exceeds appetite" in errs
    assert "needs an owner" in errs
    assert "duplicate id" in errs


def test_validator_rejects_bad_gap_rows():
    row = {"function": "PROTECT", "category_id": "DE.CM", "current_tier": "4", "target_tier": "2"}
    errs = "\n".join(g.validate([row], []))
    assert "does not belong" in errs and "above target" in errs


def test_report_is_up_to_date():
    assert g.OUT.read_text() == g.report(g.read(g.GAP), g.read(g.RISK)), "run scripts/grc_report.py"
