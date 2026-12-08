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


def test_crosswalk_maps_every_area_to_every_framework():
    assert g.validate_crosswalk(g.read(g.CROSSWALK)) == []
    assert len(g.read(g.CROSSWALK)) == 19


def test_crosswalk_validator_flags_gaps_and_bad_hipaa_refs():
    row = {"control_area": "Backup", "nist_csf_2_0": "PR.DS-11", "cis_v8": "11", "iso_27001_2022": "8.13",
           "soc2_tsc": "A1.2", "pci_dss_4_0": "", "hipaa_security_rule": "Backup rule"}
    errs = "\n".join(g.validate_crosswalk([row, dict(row)]))
    assert "no pci_dss_4_0 mapping" in errs
    assert "should cite 45 CFR 164.x" in errs
    assert "duplicate control area" in errs


def test_report_states_exposure_reduction():
    text = g.report(g.read(g.GAP), g.read(g.RISK))
    assert "Planned treatments cut total risk exposure" in text
    assert "Residual risk heat map" in text


def test_vendor_questionnaire_weights_total_100():
    rows = g.read(g.ROOT / "vendor" / "vendor_risk_questionnaire.csv")
    assert sum(int(r["weight"]) for r in rows) == 100
    assert len({r["id"] for r in rows}) == len(rows)
    assert all(r["short_form"] in ("yes", "no") for r in rows)
