"""The process log must refuse anything that could carry personal details."""
import csv

import log_tool
import pytest

PROFILE = """# Jordan Example
## 6. Risk Analyst, Northwind Analytics (Toronto)
### Earlier roles
## 3. Education
"""


def row(**changes):
    base = {
        "date": "2026-12-10", "plugin_version": "0.2.0", "skill": "experience-interview",
        "step": "interview-round", "minutes": "28", "questions_asked": "14",
        "questions_skipped": "3", "outcome": "completed", "stuck_point": "none",
        "rating": "4", "friction_note": "",
    }
    base.update(changes)
    return base


@pytest.fixture
def terms(tmp_path):
    p = tmp_path / "profile.md"
    p.write_text(PROFILE, encoding="utf-8")
    return log_tool.profile_terms(str(p))


def test_valid_row_passes(terms):
    assert log_tool.validate_row(row(friction_note="Asked the same thing twice"), terms)


def test_profile_terms_skip_generic_heading_words(terms):
    assert {"jordan", "northwind", "toronto", "risk", "analyst"} <= terms
    assert "education" not in terms and "earlier" not in terms


@pytest.mark.parametrize("note", [
    "Jordan found this slow",                 # candidate's name
    "Questions about Northwind were unclear",  # employer from the profile
    "Took 45 minutes",                         # digits
    "Email me at someone@example.com",         # email
    "See https://example.com",                 # link
    "=HYPERLINK(\"x\")",                       # spreadsheet formula
    "x" * 141,                                 # too long
    "Résumé review was fine; mostly",          # characters outside the allowed set
])
def test_risky_notes_are_refused(note, terms):
    with pytest.raises(log_tool.LogError):
        log_tool.validate_row(row(friction_note=note), terms)


@pytest.mark.parametrize("changes", [
    {"skill": "someone-elses-skill"},
    {"step": "lunch"},
    {"minutes": "-5"},
    {"minutes": "601"},
    {"minutes": "about ten"},
    {"questions_skipped": "15"},
    {"outcome": "great"},
    {"stuck_point": "my manager"},
    {"rating": "7"},
    {"date": "2026-13-01"},
    {"date": "Dec 10"},
    {"plugin_version": "latest"},
])
def test_values_outside_the_lists_are_refused(changes, terms):
    with pytest.raises(log_tool.LogError):
        log_tool.validate_row(row(**changes), terms)


def test_extra_column_is_refused(terms):
    with pytest.raises(log_tool.LogError):
        log_tool.validate_row({**row(), "employer": "Northwind"}, terms)


def test_append_check_export_round_trip(tmp_path):
    log = tmp_path / "Logs" / "process-log.csv"
    out = tmp_path / "export.csv"
    assert log_tool.main(["init", str(log)]) == 0
    assert log_tool.main([
        "append", str(log), "--skill", "candidate-setup", "--step", "setup",
        "--minutes", "12", "--outcome", "completed", "--rating", "5",
        "--note", "Smooth", "--version", "0.2.0",
    ]) == 0
    assert log_tool.main(["check", str(log)]) == 0
    assert log_tool.main(["export", str(log), str(out)]) == 0
    with open(out, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1 and rows[0]["friction_note"] == "Smooth"


def test_refused_append_writes_nothing(tmp_path):
    log = tmp_path / "process-log.csv"
    log_tool.main(["init", str(log)])
    before = log.read_text(encoding="utf-8")
    code = log_tool.main([
        "append", str(log), "--skill", "tailor-resume", "--step", "tailor",
        "--minutes", "20", "--outcome", "completed", "--note", "Call 555 0142",
        "--version", "0.2.0",
    ])
    assert code == 1
    assert log.read_text(encoding="utf-8") == before


def test_export_refuses_a_hand_edited_bad_row(tmp_path):
    log = tmp_path / "process-log.csv"
    log_tool.main(["init", str(log)])
    with open(log, "a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=log_tool.COLUMNS).writerow(row(friction_note="Met Sam at 3pm"))
    out = tmp_path / "export.csv"
    assert log_tool.main(["export", str(log), str(out)]) == 1
    assert not out.exists()
