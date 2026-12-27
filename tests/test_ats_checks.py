import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.ats_checks import run_ats_checks


def test_flags_missing_contact_info_and_metrics() -> None:
    resume = """
    Skills: Python, SQL
    Projects:
    - Worked on a web app.
    """
    rules = {f.rule for f in run_ats_checks(resume)}
    assert "MISSING_EMAIL" in rules
    assert "MISSING_PHONE" in rules
    assert "NO_QUANTIFIED_METRICS" in rules


def test_clean_resume_passes_core_checks() -> None:
    resume = """
    Aparna A
    aparna@example.com | +91 9876543210
    Education: BCA Honours
    Experience: Internship in Python and Django
    Skills: Python, Django, SQL
    Projects:
    - Built a SQL static analyzer with 11 passing unit tests.
    """
    rules = {f.rule for f in run_ats_checks(resume)}
    assert "MISSING_EMAIL" not in rules
    assert "MISSING_PHONE" not in rules
    assert "NO_QUANTIFIED_METRICS" not in rules
    assert "WEAK_BULLET_VERBS" not in rules


if __name__ == "__main__":
    test_flags_missing_contact_info_and_metrics()
    test_clean_resume_passes_core_checks()
    print("All 2 ATS check tests passed!")